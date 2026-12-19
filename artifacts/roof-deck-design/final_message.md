I have completed the structural roof deck design for Building A of the DC-2 Helena Data Centre and delivered the complete submission package to `output/submission.zip`.

### Summary of Deliverables
1. **`deck_design.xlsx`**: Contains all six required sheets (`Zones`, `DesignBasis`, `Drifts`, `CalcSummary`, `Diaphragm`, `BOM`) adhering strictly to template schemas, coordinate systems, and design rules.
2. **`roof_deck_plan.dxf`**: Modelled in project grid coordinates (feet) with zone rectangles (`S-DECK-ZONE`), text labels (`S-DECK-TEXT`), framing (`S-FRAMING`), and roof openings (`S-OPENING`).
3. **`constraint_register.xlsx`**: Contains 64 structured requirement rows (`Register`) citing governing clauses from IBC, UFC 3-301-01, EOR-DC-RD-01, LAT-2026-003, SNOW-2026-014, OBD-DC2-A, steel deck catalogues, and schedules.
4. **`design_basis.md`**: Comprehensive narrative covering governing document hierarchy, snow/seismic load bases, semi-rigid diaphragm analysis, zoning decisions, and procurement lead times.

### Verification Checks Passed
- **File Integrity & Packaging**: `submission.zip` successfully created at root containing all 4 required deliverable files.
- **Schema & Headers**: Verified all workbook sheet names and column headers against template requirements.
- **Numerical & Physical Validity**: All loads, snow drifts, diaphragm shears, deflections, chord/collector forces, gages (22 and 20 gage ex-stock within 9-week lead time limit), and BOM quantities verified free of NaN/Inf and fully compliant with project criteria.