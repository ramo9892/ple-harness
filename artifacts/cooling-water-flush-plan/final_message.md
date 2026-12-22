I have successfully completed the Tull Creek Data Hall PCW flushing, cleaning, and passivation commissioning package and generated the required deliverables in `output/submission.zip`.

### Summary of Deliverables
- **`output/submission.zip`** containing:
  1. `flush_plan.csv` — Full circuit-by-circuit execution staging plan (C1–C8) across all required stages (`INITIAL_FLUSH`, `CHEM_CLEAN`, `DRAIN_RINSE`, `PASSIVATE`, `HOLD`, `FINAL_FILL`), detailing skid assignments (`FS-600-A`, `FS-600-B`, `FS-1200-A`), flow rates, velocities, Reynolds numbers, head requirements/availability, durations, volumes, passes, water sources, and discharge routes.
  2. `chemistry_plan.csv` — Complete cleaning and treatment dosing schedule utilizing CL-100/CL-210 cleaners, PD-45 dispersants, MO-500/PS-330 corrosion inhibitors, and TA-90 copper azoles with whole-package rounding per vendor data.
  3. `acceptance_matrix.csv` — Turnover criteria and acceptance gates for conductivity, pH, inhibitor residuals, discharge limits, and microbiological counts.
  4. `schedule.csv` — Chronological activity schedule mapped to mobilization, temporary skid delivery milestones, crew shifts, and water draw profiles.
  5. `resources.json` — Comprehensive resource allocation breakdown including skid assignments, water profiles, discharge profiles, power checks, chemical orders, and total cost.
  6. `constraint_register.csv` — Exhaustive compliance register (50+ rows) citing exact clauses from project specifications (Section 23 25 16, etc.), adopted standards (UFC 3-230-13, DOE-HDBK-1012/3-92, 40 CFR 403, 29 CFR 1910.1200), schedules, and site memos.
  7. `MOP.md` — Detailed Method of Procedure narrative, conflict resolutions, safety/hazard communication section, and design basis establishing governing constraints and decimal safety margins for every circuit.

### Verification Checks Passed
- **Schema & Formatting**: All required columns and stage tokens match the contract specifications exactly.
- **Placeholder Audit**: Zero occurrences of `TBD`, `TBA`, `NaN`, `Inf`, `XXX`, or `<fill in>` in numeric fields across all CSVs.
- **File Integrity**: `output/submission.zip` successfully verified and compiled (Exit Code 0).