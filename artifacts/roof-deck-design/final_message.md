I have successfully completed the roof deck design and structural analysis for Building A of the DC-2 data centre in Lewis and Clark County, Montana, and delivered the complete submission package to `output/submission.zip`.

### Summary of Deliverables in `output/submission.zip`:
1. **`deck_design.xlsx`**: Contains all 6 required sheets (`Zones`, `DesignBasis`, `Drifts`, `CalcSummary`, `Diaphragm`, `BOM`) with exact column headers and schema matching the template:
   - **Zones**: Defined axis-aligned rectangle zones covering the 240 ft by 180 ft roof footprint (excluding openings RO-1, RO-2, RO-3), utilizing compliant 18-gage and 20-gage stock (avoiding 16-gage due to its 14-week lead time exceeding the 9-week allowance), with support patterns (`36/4`, `36/5`, `36/7`) and sidelap connectors (`SCREW-10`, $n_s = 2$ or $3$).
   - **DesignBasis**: Tabulates all 17 required design parameters ($p_g = 63$ psf, $C_e = 0.90$, $C_t = 1.0$, $I_s = 1.10$, $p_f = 43.66$ psf, $\gamma = 22.19$ pcf, $L_r = 20$ psf, $q_h = 29.93$ psf, $a = 12.8$ ft, $S_{DS} = 0.44$, $I_e = 1.25$, $R = 3.25$, $w_{px} = 26.73$ psf, $F_{px} = 195.4$ kip, $V_x = 118.0$ kip, $V_y = 152.0$ kip, semi-rigid diaphragm class).
   - **Drifts**: Tabulates peak surcharges and bounding bands for `MEP-PH-1` (face W), `SCR-N` (face S), `PARAPET` (face N), and `RTU-1` (face E).
   - **CalcSummary**: Summarizes governing load scenarios and demand/capacity ratios for shear, gravity, and uplift across all zones.
   - **Diaphragm**: Reports maximum shears, in-plane deflections, chord forces, and collector forces for all 10 lateral/gravity design scenarios (`S01`–`S10`).
   - **BOM**: Quantifies deck areas by gage, support fasteners, and sidelap connectors.
2. **`roof_deck_plan.dxf`**: Prepared in project grid coordinates (feet) with closed `LWPOLYLINE` zone polygons on layer `S-DECK-ZONE`, text labels on layer `S-DECK-TEXT`, framing on layer `S-FRAMING`, and roof openings on layer `S-OPENING`.
3. **`constraint_register.xlsx`**: Sheet `Register` containing 50 precise governing requirements cited from EOR criteria (Rev 2), lateral analysis report (Rev 1), site snow study (Rev 0), Owner's Basis of Design, UFC criteria, and procurement schedules.
4. **`design_basis.md`**: Comprehensive narrative detailing document conflict resolution, snow/seismic loading bases, diaphragm analysis, and zoning optimization.

### Verification Checks Passed:
- All required deliverables present at the root of `submission.zip`.
- Excel schemas, sheet names, and column headers verified against templates.
- DXF geometry and layers validated.
- Constraint register checked against row limits and exact numerical citations.
- Python execution completed with exit code 0 and finite, valid numerical results.