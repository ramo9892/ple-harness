I have completed the MEP coordination and BIM modeling task for the data hall (`dc_model hall_seed005_d100`).

### Deliverables
1. **Model Script**: Created a self-contained Python script at `output/solution.py` that builds the complete IFC4 model using `ifcopenshell`.
2. **IFC4 BIM Model**: Generated the coordinated IFC4 model at `output/model.ifc` (default path) containing:
   - Data hall room spatial structure, access floor plenum, structural columns, and 94 server/distributor racks (`IfcFurniture`) with precise row allocations and facings.
   - 16 CRAH units (`IfcEnergyConversionDevice`) and 4 PDUs (`IfcElectricDistributionBoard`).
   - 104 sprinkler heads (`IfcFlowTerminal`) with required clearance zones.
   - Three routed overhead services (Telecom cable tray `IfcCableCarrierSegment`, Power busway `IfcFlowSegment`, Chilled water pipe `IfcPipeSegment`) routed clash-free through the overhead plenum.
   - Support hangers (`IfcBuildingElementProxy`) and service drops (`IfcBuildingElementProxy`).
3. **Reconciliation Log**: Produced `output/reconciliation.json` documenting drawing notes, numeric clearances, sizes, and how they were applied.

### Verification & Checks Passed
- **Syntax & Execution**: Script executes headlessly and deterministically in under 5 seconds (exiting with code 0).
- **Schema & IFC Structure**: Validated IFC4 file structure containing all spatial elements, products, assemblies, and relationships.
- **Clash & Code Compliance**: Zero hard clashes, adherence to 2600 mm headroom, sprinkler standoff rules, busway support spacing, and service separations.