# Copyright 2026 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""PLE Engineering Harness v4 (Pi + Session Continuity + Pre-Exit Audit Gate)."""

from __future__ import annotations

import asyncio
import json
import os
import pathlib
import re
import shlex
import shutil
import subprocess
import tempfile
from typing import Any

import taskbridge

HERE = pathlib.Path(__file__).resolve().parent
PI = shutil.which("pi") or str(HERE / "node_modules" / ".bin" / "pi")
THINKING = "high"
STOP_BEFORE_SEC = 90
CATALOG_TIMEOUT_SEC = 30
MAX_RATE_LIMIT_RETRIES = 40
MAX_REPAIR_PASSES = 2

COMPAT = {
    "supportsStrictTools": False,
    "supportsMidConvoEffort": False,
    "supportsMidConvoSystemMessages": False,
    "supportsMidConvoToolChanges": False,
}
UNKNOWN_MODEL = {
    "input": ["text", "image"],
    "contextWindow": 1000000,
    "maxTokens": 65536,
}
NOTE = (
    "You are a senior physical-engineering agent. Your tools act on the task's"
    " Linux container (working directory: {workdir}, no internet access).\n"
    "WORKFLOW:\n"
    "1. BATCH DISCOVERY: In your FIRST bash call, inspect workspace files,"
    " input/, output/ stubs, and installed Python packages together in ONE"
    " command. Never probe one package per call.\n"
    "2. STRUCTURED + VISUAL READING: Read instructions, output stubs, and"
    " structured files (IFC/JSON/CSV/YAML/MD/PDF) first. For engineering"
    " drawing PNGs/images, inspect them directly with the `read` tool (never"
    " decode PNG bytes manually with struct/zlib).\n"
    "3. CORPUS-WIDE EVIDENCE LEDGER & TEMPLATE EXACTNESS: Scan ALL project"
    " folders (drawings, specs, manuals, emails, RFIs, addenda, surveys,"
    " templates) before coding. Resolve document conflicts (latest addendum,"
    " RFI, or as-built supersedes older docs). Preserve exact template sheet"
    " names, column headers, units, and catalogue codes verbatim—never invent"
    " IDs or emit NaN/Inf. Replace any stub at the exact required path.\n"
    "4. EXHAUSTIVE REQUIREMENT & SELF-AUDIT: When a task requires a"
    " constraint register / compliance matrix, sweep EVERY document in the"
    " corpus (specs, drawings, addenda, RFIs, emails, manuals, BOD, reports)"
    " so recall is comprehensive (typically 40-60+ distinct cited clauses,"
    " never stopping early at 15-25 rows) while keeping high citation"
    " accuracy. Optimize design cost/material within governing constraints"
    " (using project unit-price/cost schedules when provided), and exclude"
    " out-of-scope or superseded memos from the register. Before replying"
    " done, run Python checks to verify syntax,"
    " execution (exit code 0), finite numbers (no NaN/Inf), units, schemas,"
    " and physical/code constraints. Fix any failure and re-verify.\n"
    "5. Reply with a concise summary of what you delivered, where, and what"
    " checks passed. Never search /opt/harness or look for grader/eval scripts."
)

PREFLIGHT_SCRIPT = r"""
import json, os, pathlib

root = pathlib.Path(os.getcwd())
lines = [f"WORKDIR: {root}"]

# Installed key engineering packages
pkgs = []
for mod in ["numpy", "scipy", "pandas", "openpyxl", "ezdxf", "ifcopenshell", "fitz", "pdfplumber", "docx", "reportlab", "PIL", "cv2", "matplotlib", "sympy"]:
    try:
        __import__(mod)
        pkgs.append(mod)
    except Exception:
        pass
lines.append("PYTHON_PKGS: " + (", ".join(pkgs) if pkgs else "stdlib-only"))

# Compact workspace file tree (up to 80 files)
files = [p for p in sorted(root.rglob("*")) if p.is_file() and "__pycache__" not in p.parts and not p.name.startswith(".")]
lines.append(f"FILES ({len(files)} total):")
for f in files[:80]:
    rel = f.relative_to(root)
    lines.append(f"  - {rel} ({f.stat().st_size} B)")
if len(files) > 80:
    lines.append(f"  ... (+{len(files) - 80} more)")
prio_kw = ("addend", "rfi", "memo", "email", "cost", "price", "bid", "spec", "bod", "change", "geotech", "survey", "schedule")
prio = [f for f in files if any(k in str(f).lower() for k in prio_kw)]
if prio:
    lines.append(f"HIGH_PRIORITY_DOCS ({len(prio)}):")
    for pf in prio[:35]:
        lines.append(f"  * {pf.relative_to(root)} ({pf.stat().st_size} B)")

# Inspect templates (Excel sheets/headers, DXF layers)
tpl_files = [f for f in files if "template" in str(f).lower() or f.parent.name.lower() == "templates"]
if tpl_files:
    lines.append("TEMPLATE_SCHEMAS:")
    for tf in tpl_files[:12]:
        rel = tf.relative_to(root)
        suf = tf.suffix.lower()
        if suf == ".xlsx":
            try:
                import openpyxl
                wb = openpyxl.load_workbook(tf, read_only=True, data_only=True)
                lines.append(f"  XLSX {rel}: sheets={wb.sheetnames}")
                for sn in wb.sheetnames[:12]:
                    ws = wb[sn]
                    hdr = []
                    for row in ws.iter_rows(min_row=1, max_row=3, values_only=True):
                        vals = [str(v)[:30] for v in row if v is not None]
                        if vals:
                            hdr.append(vals[:12])
                    if hdr:
                        lines.append(f"    [{sn}] top_rows={hdr[:2]}")
                wb.close()
            except Exception as e:
                lines.append(f"  XLSX {rel}: read_err={e}")
        elif suf == ".dxf":
            try:
                import ezdxf
                doc = ezdxf.readfile(str(tf))
                layers = [l.dxf.name for l in doc.layers]
                lines.append(f"  DXF {rel}: layers={layers[:25]}")
            except Exception as e:
                lines.append(f"  DXF {rel}: read_err={e}")

print("PREFLIGHT_START")
print("\n".join(lines)[:7000])
print("PREFLIGHT_END")
"""

AUDIT_SCRIPT = r"""
import json, os, pathlib, py_compile, subprocess, sys, zipfile

issues = []
root = pathlib.Path(os.getcwd())
expected_paths = json.loads(os.environ.get("PLE_EXPECTED_OUTPUTS", "[]"))

# 1. Verify every explicit output/ path mentioned in the instruction exists
for ep in expected_paths:
    ep_path = pathlib.Path(ep) if ep.startswith("/") else (root / ep)
    if not ep_path.exists():
        # Check if the file was accidentally written under a different output/ folder
        alt = [str(x) for x in root.rglob(ep_path.name) if x.is_file() and x != ep_path][:3]
        hint = f" (found misplaced copy at: {', '.join(alt)})" if alt else ""
        issues.append(f"Missing required deliverable at exact path {ep_path}{hint}")

# 2. Scan all output/ directories up to depth 3 inside workdir
out_dirs = [d for d in sorted(root.rglob("output")) if d.is_dir() and len(d.relative_to(root).parts) <= 3]
targets = []
for od in out_dirs:
    targets.extend(
        p for p in sorted(od.rglob("*"))
        if p.is_file() and not p.name.startswith(".") and "__pycache__" not in p.parts
    )
# Also check if files were put in root/output when a single project subdir exists
sub_projects = [d for d in root.iterdir() if d.is_dir() and d.name not in ("output", "input", "tmp", "__pycache__") and not d.name.startswith(".")]
if (root / "output").is_dir() and any((root / "output").iterdir()) and len(sub_projects) == 1:
    sp = sub_projects[0]
    if not (sp / "output").is_dir() or not any((sp / "output").iterdir()):
        issues.append(f"Deliverables were written to {root / 'output'} instead of project subfolder {sp / 'output'} — verify exact required path in the instruction!")

for p in targets:
    rel = str(p.relative_to(root))
    size = p.stat().st_size
    if size == 0:
        issues.append(f"Empty 0-byte deliverable: {rel}")
        continue
    suf = p.suffix.lower()
    if suf in (".py", ".txt", ".md", ".json", ".csv", ".yaml", ".yml"):
        txt = p.read_text(errors="ignore")
        if "Submission stub" in txt or "replace this whole file with your model script" in txt:
            issues.append(f"Unreplaced stub detected in {rel}")
            continue
    if suf == ".json":
        try:
            json.loads(p.read_text(errors="ignore"))
        except Exception as e:
            issues.append(f"Invalid JSON in {rel}: {e}")
    elif suf == ".zip":
        try:
            with zipfile.ZipFile(p) as zf:
                bad = zf.testzip()
                if bad:
                    issues.append(f"Corrupt ZIP entry {bad} in {rel}")
                for name in zf.namelist():
                    if name.lower().endswith("constraint_register.xlsx"):
                        try:
                            import io, openpyxl
                            wb = openpyxl.load_workbook(io.BytesIO(zf.read(name)), read_only=True, data_only=True)
                            data_rows = 0
                            for ws in wb.worksheets:
                                for row in ws.iter_rows(min_row=2, values_only=True):
                                    if any(v is not None and str(v).strip() for v in row):
                                        data_rows += 1
                            wb.close()
                            if data_rows < 35:
                                issues.append(
                                    f"{name} inside {rel} has only {data_rows} populated rows — sweep ALL remaining corpus documents (RFIs, addenda, drawings, manuals, emails, BOD) to capture missed governing constraints with exact doc/clause citations (target 40-60+ verified rows) and rebuild {rel}."
                                )
                        except Exception as e:
                            issues.append(f"Could not inspect {name} inside {rel}: {e}")
        except Exception as e:
            issues.append(f"Invalid ZIP {rel}: {e}")
    elif suf == ".py":
        try:
            py_compile.compile(str(p), doraise=True)
        except Exception as e:
            issues.append(f"Python syntax error in {rel}: {e}")
            continue
        if p.name == "solution.py":
            txt = p.read_text(errors="ignore")
            cmd = [sys.executable, str(p)]
            if "sys.argv" in txt:
                cmd.append("/tmp/_ple_audit_out.ifc")
            try:
                res = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
                if res.returncode != 0:
                    err = (res.stderr or res.stdout or "").strip()[-1500:]
                    issues.append(f"Runtime crash executing {rel} (exit {res.returncode}):\n{err}")
            except subprocess.TimeoutExpired:
                issues.append(f"Timeout (>60s) executing {rel}")

print("AUDIT_JSON:" + json.dumps(issues))
"""


def provider() -> tuple[str, dict[str, Any]]:
  if os.environ.get("ANTHROPIC_BASE_URL"):
    return "anthropic", {
        "baseUrl": os.environ["ANTHROPIC_BASE_URL"],
        "api": "anthropic-messages",
        "apiKey": "$ANTHROPIC_API_KEY",
        "compat": COMPAT,
    }
  if os.environ.get("GOOGLE_GEMINI_BASE_URL"):
    return "google", {
        "baseUrl": os.environ["GOOGLE_GEMINI_BASE_URL"] + "/v1beta",
        "api": "google-generative-ai",
        "apiKey": "$GEMINI_API_KEY",
    }
  return "model", {
      "baseUrl": os.environ["MODEL_BASE_URL"],
      "api": "openai-completions",
      "apiKey": "$MODEL_API_KEY",
  }


def in_catalog(name: str, model: str, env: dict[str, str]) -> bool:
  try:
    out = subprocess.run(
        [PI, "--offline", "--list-models", model],
        env=env,
        capture_output=True,
        text=True,
        timeout=CATALOG_TIMEOUT_SEC,
        check=False,
    ).stdout
  except (subprocess.TimeoutExpired, OSError):
    return False
  return any(line.split()[:2] == [name, model] for line in out.splitlines())


def configure(
    agent_dir: pathlib.Path,
    relay: taskbridge.Relay,
    session: taskbridge.Session,
    env: dict[str, str],
) -> tuple[str, str]:
  model = os.environ["MODEL_NAME"]
  name, config = provider()
  models = agent_dir / "models.json"
  models.write_text(json.dumps({"providers": {name: config}}))
  if not in_catalog(name, model, env):
    config["models"] = [{"id": model, "name": model, **UNKNOWN_MODEL}]
    models.write_text(json.dumps({"providers": {name: config}}))
  settings = {
      "defaultProjectTrust": "never",
      "quietStartup": True,
      "cacheWarming": "off",
      "retry": {"maxRetries": 6, "maxAgentDelayMs": 60000},
  }
  (agent_dir / "settings.json").write_text(json.dumps(settings))
  servers = {
      s["name"]: {"url": relay.mcp_url(s["name"]), "timeout": 300}
      for s in session.mcp_servers
  }
  (agent_dir / "mcp.json").write_text(json.dumps({"mcpServers": servers}))
  return name, model


def extract_expected_outputs(instruction: str) -> list[str]:
  """Extracts explicit deliverable paths containing 'output/' from instruction."""
  raw = re.findall(
      r"(?:/[A-Za-z0-9_.\-/]+/)?output/[A-Za-z0-9_.\-]+\.[A-Za-z0-9]+",
      instruction,
  )
  seen: list[str] = []
  for item in raw:
    clean = item.rstrip(".,;:)'\"`")
    if clean not in seen:
      seen.append(clean)
  abs_names = {os.path.basename(p) for p in seen if p.startswith("/")}
  dedup = [p for p in seen if p.startswith("/") or os.path.basename(p) not in abs_names]
  return dedup[:10]


async def run_preflight(session: taskbridge.Session) -> str:
  """Collects zero-token workspace tree, installed pkgs, and template schemas."""
  cmd = (
      f"cd {shlex.quote(session.workdir)} || exit 0\n"
      f"python3 - << 'PYEOF'\n{PREFLIGHT_SCRIPT}\nPYEOF"
  )
  try:
    res = await session.exec(cmd, timeout_sec=30)
  except Exception as exc:
    await session.log(f"harness: preflight failed: {exc}")
    return ""
  out = str(res.get("output") or "")
  if "PREFLIGHT_START" in out and "PREFLIGHT_END" in out:
    body = out.split("PREFLIGHT_START", 1)[1].split("PREFLIGHT_END", 1)[0].strip()
    await session.log(f"harness: preflight indexed {len(body)} chars")
    return body
  return ""


async def audit_deliverables(session: taskbridge.Session) -> tuple[str, list[str]]:
  """Runs fast deterministic deliverable checks inside the task container.

  Returns (status, issues) where status is 'PASS', 'FAIL', or 'UNKNOWN'.
  """
  expected = extract_expected_outputs(session.instruction)
  env_prefix = f"PLE_EXPECTED_OUTPUTS={shlex.quote(json.dumps(expected))}"
  cmd = (
      f"cd {shlex.quote(session.workdir)} || exit 0\n"
      f"{env_prefix} python3 - << 'PYEOF'\n{AUDIT_SCRIPT}\nPYEOF"
  )
  last_err = "missing or malformed AUDIT_JSON output"
  for attempt in range(1, 3):
    try:
      res = await session.exec(cmd, timeout_sec=90)
    except Exception as exc:
      last_err = f"audit exec failed: {exc}"
      await session.log(f"harness: audit attempt {attempt}/2 error: {exc}")
      continue
    out = str(res.get("output") or "")
    for line in reversed(out.splitlines()):
      if line.startswith("AUDIT_JSON:"):
        try:
          parsed = json.loads(line[len("AUDIT_JSON:"):])
          if isinstance(parsed, list):
            issues = [str(x) for x in parsed]
            return ("FAIL", issues) if issues else ("PASS", [])
        except ValueError as exc:
          last_err = f"malformed AUDIT_JSON: {exc}"
    await session.log(f"harness: audit attempt {attempt}/2 returned UNKNOWN ({last_err})")
  await session.log(f"harness: audit status=UNKNOWN after 2 attempts ({last_err})")
  return ("UNKNOWN", [last_err])


class Run:
  """Tracks JSON stream events from a single Pi subprocess run."""

  def __init__(self, session: taskbridge.Session, model: str):
    self.session, self.model, self.replies = session, model, 0
    self.transient_delay: float | None = None

  async def on_event(self, event: dict[str, Any]) -> None:
    kind, message = event.get("type"), event.get("message") or {}
    if kind == "message_end" and message.get("role") == "assistant":
      self.replies += 1
      text = "\n".join(
          b.get("text", "")
          for b in message.get("content") or []
          if b.get("type") == "text"
      )
      if text.strip():
        self.session.final_message = text.strip()
      if message.get("stopReason") == "error":
        err = str(message.get("errorMessage") or "")
        await self.session.log(f"pi: model error: {err}")
        low = err.lower()
        if any(
            k in low
            for k in (
                "429",
                "resource_exhausted",
                "rate limit",
                "503",
                "unavailable",
                "incomplete json",
            )
        ):
          m = re.search(r"retryDelay[^\d]*(\d+(?:\.\d+)?)s", err)
          raw_delay = float(m.group(1)) if m else 20.0
          if raw_delay > 300.0 or "free-models-per-day" in low or "perday" in low:
            await self.session.log(f"harness: daily quota exhausted (retryDelay={raw_delay:.0f}s); aborting retries")
            self.transient_delay = None
          else:
            self.transient_delay = min(max(raw_delay + 12.0, 35.0), 95.0)
      u = message.get("usage") or {}
      await self.session.usage(
          self.model,
          input_tokens=u.get("input", 0)
          + u.get("cacheRead", 0)
          + u.get("cacheWrite", 0),
          output_tokens=u.get("output", 0),
          cache_read_tokens=u.get("cacheRead", 0),
      )
    elif kind == "tool_execution_start":
      await self.session.log(
          f"pi: {event.get('toolName')} {json.dumps(event.get('args'))[:300]}"
      )
    elif kind in ("auto_retry_start", "compaction_start"):
      await self.session.log(f"pi: {kind} {json.dumps(event)[:300]}")

  async def on_line(self, line: bytes) -> None:
    try:
      event = json.loads(line)
    except ValueError:
      return
    if isinstance(event, dict):
      await self.on_event(event)


async def solve(session: taskbridge.Session) -> str:
  with tempfile.TemporaryDirectory(
      prefix="pi-",
      dir=os.environ.get("HOME") or None,
      ignore_cleanup_errors=True,
  ) as scratch:
    scratch_path = pathlib.Path(scratch)
    agent_dir = scratch_path / "agent"
    work = scratch_path / "work"
    session_file = scratch_path / "session.jsonl"
    agent_dir.mkdir()
    work.mkdir()

    async with taskbridge.Relay(session) as relay:
      env = relay.env()
      env.update(
          PI_CODING_AGENT_DIR=str(agent_dir),
          PI_OFFLINE="1",
          PI_SKIP_VERSION_CHECK="1",
          PI_TELEMETRY="0",
          NODE_NO_WARNINGS="1",
          TASK_WORKDIR=session.workdir,
      )
      name, model = await asyncio.to_thread(
          configure, agent_dir, relay, session, env
      )
      base_argv = [
          PI,
          "--print",
          "--mode",
          "json",
          "--session",
          str(session_file),
          "-nc",
          "-ns",
          "-np",
          "-na",
          "-e",
          str(HERE / "task-tools.ts"),
          "--provider",
          name,
          "--model",
          model,
          "--thinking",
          THINKING,
          "--append-system-prompt",
          NOTE.format(workdir=session.workdir),
      ]

      total_replies = 0
      rate_retries = 0
      repair_passes = 0
      preflight = await run_preflight(session)
      prompt = session.instruction
      if preflight:
        prompt = (
            session.instruction
            + "\n\n=== AUTOMATED WORKSPACE PREFLIGHT (already inspected; do NOT re-probe these) ===\n"
            + preflight
        )
      last_done = None

      while True:
        argv = list(base_argv)
        if session_file.exists() and session_file.stat().st_size > 0:
          argv.append("--continue")

        run = Run(session, model)
        last_done = await taskbridge.run_process(
            argv,
            session,
            env=env,
            cwd=str(work),
            on_line=run.on_line,
            stdin=prompt.encode(),
            stop_before_sec=STOP_BEFORE_SEC,
            log_prefix="pi: ",
        )
        total_replies += run.replies

        if run.transient_delay is not None and rate_retries < MAX_RATE_LIMIT_RETRIES:
          rate_retries += 1
          wait_s = run.transient_delay
          await session.log(
              f"harness: transient API error; sleeping {wait_s:.1f}s and"
              f" continuing session ({rate_retries}/{MAX_RATE_LIMIT_RETRIES})"
          )
          await asyncio.sleep(wait_s)
          prompt = (
              "Continue exactly where you left off. Do NOT re-read drawings or"
              " files already in your conversation context. Finish writing and"
              " verifying the required deliverables."
          )
          continue

        if repair_passes < MAX_REPAIR_PASSES:
          audit_status, issues = await audit_deliverables(session)
          if audit_status == "FAIL" and issues:
            repair_passes += 1
            if run.transient_delay is not None:
              await session.log(
                  f"harness: cooling down {run.transient_delay:.1f}s before"
                  f" repair pass {repair_passes}/{MAX_REPAIR_PASSES}"
              )
              await asyncio.sleep(run.transient_delay)
            rate_retries = max(0, MAX_RATE_LIMIT_RETRIES - 8)
            bullet_list = "\n".join(f"- {item}" for item in issues)
            await session.log(
                f"harness: pre-exit audit status=FAIL ({len(issues)} issue(s));"
                f" launching repair pass {repair_passes}/{MAX_REPAIR_PASSES}"
            )
            prompt = (
                "PRE-EXIT AUDIT FAILED — DO NOT STOP YET. Fix all issues below"
                " immediately, re-run verification until exit code 0, then"
                f" provide your final summary:\n{bullet_list}"
            )
            continue
          await session.log(f"harness: pre-exit audit status={audit_status}")
        elif repair_passes > 0:
          final_status, final_issues = await audit_deliverables(session)
          await session.log(
              f"harness: post-repair final audit status={final_status}"
              f" remaining_issues={len(final_issues)}"
          )

        break

  if not total_replies and last_done is not None:
    raise RuntimeError(
        f"pi exited with {last_done.code} before the model answered:"
        f" {last_done.stderr[-2000:]}"
    )
  return session.final_message or "(pi stopped without a final message)"
