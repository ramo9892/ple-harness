I have completed the review and verification for Ocotillo project **CFDME-2025-041** and delivered the required validation memorandum.

### Deliverable Summary
- **File Created:** `output/CFDME-2025-041_validation_memo.docx` (Professional engineering Word memo adhering strictly to Firm Validation Procedure rev 2, complete with structured tables, exact numerical rollups, unit-carrying values, and crossing times to the nearest minute).
- **Key Findings & Metrics:**
  - **Assembly Verification:** Confirmed that simulation geometry `OAS-WUI-01_revC` matches the certified test assembly (`RBFMT-25-0918` / `IWFPE-CERT-25-0374`) across all geometric parameters (50 mm leaves, 205 mm open-air cavity, 305 mm total thickness, 9-gauge 3.8 mm truss ties at 600 mm o.c.).
  - **Governing Criterion & Times:** Single-point thermal-transmission criterion governs in both test ($118\text{ min}$) and companion simulation ($131\text{ min}$).
  - **Prediction & Experimental Value:** Simulation prediction $S = 131\text{ min}$; Adopted experimental value $D = 118\text{ min}$.
  - **Bianca's Figure Disposition:** Rejected $129\text{ min}$ proposed by Bianca Rennert as $D$ due to lack of a reissued laboratory test report and calibration certification per Procedure rev 2 §6.
  - **Validation Arithmetic & Comparison:** Model error $E = S - D = \mathbf{+13\text{ min}}$. Validation uncertainty $u_{val} = \pm \mathbf{9\text{ min}}$ (RSS of $u_{num} = \pm 4\text{ min}$, $u_{inp} = \pm 6\text{ min}$, $u_{exp} = \pm 5\text{ min}$). Primary acceptance criterion ($\pm 10\%$ of $D$) is $\pm \mathbf{11.8\text{ min}}$ ($106.2\text{ min}$ to $129.8\text{ min}$).
  - **Comparison Against Limits:** $|E| = 13\text{ min} > 11.8\text{ min}$ (primary acceptance criterion **not met**); $|E| = 13\text{ min} > 9\text{ min}$ (discrepancy resolved as an actionable model error). Largest prediction that would have cleared criterion is $\mathbf{129.8\text{ min}}$ ($129\text{ min}$).
  - **Diagnostic Comparisons:** Criteria time separation is virtually identical ($45\text{ min}$ in test vs. $46\text{ min}$ in run). Thermal bridging differential (governing point above 9-point mean) is $85\text{ °C}$ in test vs. $91.2\text{ °C}$ ($91\text{ °C}$) in run, indicating slight under-estimation of tie thermal bridge contact resistance in the model.
  - **Rework & Phase 1 Impact:** Rework belongs in the thermal tie through-wall treatment; no rework has been started yet (peer review items 2, 3, 4, 5, 7, and 9 remain open). Section 7 stub is populated, allowing Reviewing Engineer Marguerite Falk, PE, to close **Item 6** of the Peer Review Checklist.
  - **Wildfire Scope & Rating Impact:** E119 furnace data validates compartment-fire thermal transmission, not wildfire survival. Substantiating $129\text{ min}$ would upgrade the rating from 1-hour ($60\text{ min}$) to 2-hour ($120\text{ min}$), but rating changes are reserved exclusively to Ironwood FPE. Firm stamp reads: *"CFD thermal analysis only. Fire-resistance rating certified separately by others."*
  - **Client Transmission:** Includes a ready-to-send paragraph for Bianca Rennert today.

### Checks Passed
- Executed Python verification checks confirming document generation, structural integrity, non-zero file size, and correct numerical formatting. All requirements met with zero NaN/Inf values and exact unit adherence.