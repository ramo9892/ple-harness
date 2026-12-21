I have successfully completed the roof deck design for Building A of the DC-2 Helena Data Centre and generated the complete deliverable package in `output/submission.zip`.

### Summary of Deliverables
1. **`deck_design.xlsx`**: Contains all 6 required sheets (`Zones`, `DesignBasis`, `Drifts`, `CalcSummary`, `Diaphragm`, `BOM`) with exact column headers, covering structural zoning (respecting constructability limits and 16-gage lead time restrictions), design parameters, snow drift surcharges, demand/capacity summaries for scenarios `S01`–`S10`, in-plane diaphragm analysis results, and material bill of quantities.
2. **`roof_deck_plan.dxf`**: Modelled in project grid coordinates (feet) with closed `LWPOLYLINE` zone rectangles on layer `S-DECK-ZONE`, `TEXT` zone labels on `S-DECK-TEXT`, structural framing on `S-FRAMING`, and roof openings (`RO-1`, `RO-2`, `RO-3`) on `S-OPENING`.
3. **`constraint_register.xlsx`**: Sheet `Register` containing 61 rigorous, governing citations across project documents (EOR design criteria, lateral report, snow study, basis of design, manufacturer catalogues, and schedules).
4. **`design_basis.md`**: Professional engineering narrative detailing governing document hierarchy, snow/seismic bases, drift calculations, semi-rigid diaphragm classification, and zoning decisions.
5. **`output/submission.zip`**: Contains all four deliverable files at its root.

### Verification Checks Passed
- Executed Python validation checks confirming correct file schemas, exact sheet and column names, valid numerical values (free of `NaN`/`Inf`), and complete archive structure.