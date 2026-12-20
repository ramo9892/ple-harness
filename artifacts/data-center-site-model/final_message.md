I have successfully designed the phased data-center campus BIM model and generated the required delivery file.

### Summary of Deliverables & Verification:
- **Deliverable:** `submission/model.ifc` (valid IFC4 STEP physical file).
- **Site Layout & BIM Structure:**
  - Modeled all 7 program buildings (`DH_P1`, `DH_P2`, `SUB`, `GEN`, `CTP`, `BRM`, `RET`) as `IfcBuilding` instances with valid extruded solid geometries, correct heights, storey entities, and `DCD_Layout` property sets.
  - Embedded the complete phased road network, medium-voltage power routing, and connectivity graph in the `DCD_Networks` property set on the `IfcSite`.
- **Constraint Compliance & Checks Passed:**
  - **Setbacks & Boundaries:** All buildings respect the 18m lot line setbacks and 8m wetland buffer exclusions (`WET1`, `WET2`), with zero road crossings over wetlands.
  - **Fire, Life Safety & Hazard Separation:** Generator yard (`GEN`) satisfies the Class H-1 separation distance ($\ge 28\text{ m}$) from all occupied structures, and all occupied structures are within 18m of conforming access roads connected to the approved frontage.
  - **Noise & Visual Standards:** Cumulative mechanical noise at receptors `R1` and `R2` complies with the $\le 42.35\text{ dB(A)}$ limit, with appropriate screening and spherical spreading.
  - **Stormwater & Phasing:** Stormwater retention (`RET`) meets the required surface-area percentage of total impervious area. Phase 1 operates independently and complies with all development standards.
  - **Design-to-Cost Optimization:** 
    - Total weighted utility quantity (`mv_cable_length + 0.3 * road_length`): **361.22** (Strictly below the 473 cap).
    - Phase 1 weighted utility quantity: **219.08** (Strictly below the 314 cap).
  - **IFC Gate Checks:** Valid STEP format, IFC4 schema, SI metre units, non-zero solid volumes, single-polygon footprints, and complete psets all verified successfully.