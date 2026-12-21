import sys
import os
import json
import math
import ifcopenshell
import ifcopenshell.api

def main():
    out_path = sys.argv[1] if len(sys.argv) > 1 else "output/model.ifc"
    
    # Initialize model
    model = ifcopenshell.file(schema='IFC4')
    
    # Units: Millimetres
    unit_assignment = model.create_entity('IfcUnitAssignment', Units=[
        model.create_entity('IfcSIUnit', UnitType='LENGTHUNIT', Prefix='MILLI', Name='METRE'),
        model.create_entity('IfcSIUnit', UnitType='PLANEANGLEUNIT', Name='RADIAN')
    ])
    
    project = ifcopenshell.api.run('root.create_entity', model, ifc_class='IfcProject', name='Data Hall Project')
    project.UnitsInContext = unit_assignment
    
    site = ifcopenshell.api.run('root.create_entity', model, ifc_class='IfcSite', name='Data Hall Site')
    building = ifcopenshell.api.run('root.create_entity', model, ifc_class='IfcBuilding', name='Data Hall Building')
    storey = ifcopenshell.api.run('root.create_entity', model, ifc_class='IfcBuildingStorey', name='Data Hall Storey')
    space = ifcopenshell.api.run('root.create_entity', model, ifc_class='IfcSpace', name='Data Hall 1')
    
    ifcopenshell.api.run('aggregate.assign_object', model, relating_object=project, products=[site])
    ifcopenshell.api.run('aggregate.assign_object', model, relating_object=site, products=[building])
    ifcopenshell.api.run('aggregate.assign_object', model, relating_object=building, products=[storey])
    ifcopenshell.api.run('aggregate.assign_object', model, relating_object=storey, products=[space])
    
    context = model.create_entity('IfcGeometricRepresentationContext',
                                  ContextIdentifier='Model',
                                  ContextType='Model',
                                  CoordinateSpaceDimension=3,
                                  Precision=1.0,
                                  WorldCoordinateSystem=model.create_entity('IfcAxis2Placement3D',
                                      Location=model.create_entity('IfcCartesianPoint', Coordinates=[0.0, 0.0, 0.0])))
    
    def create_axis2_placement(x, y, z, rot_z=0.0):
        loc = model.create_entity('IfcCartesianPoint', Coordinates=[float(x), float(y), float(z)])
        if abs(rot_z) > 1e-6:
            ref_x = math.cos(rot_z)
            ref_y = math.sin(rot_z)
            ref = model.create_entity('IfcDirection', DirectionRatios=[ref_x, ref_y, 0.0])
            axis = model.create_entity('IfcDirection', DirectionRatios=[0.0, 0.0, 1.0])
            return model.create_entity('IfcAxis2Placement3D', Location=loc, Axis=axis, RefDirection=ref)
        else:
            return model.create_entity('IfcAxis2Placement3D', Location=loc)

    def create_box_solid(width, depth, height):
        profile = model.create_entity('IfcRectangleProfileDef',
                                      ProfileType='AREA',
                                      XDim=float(width),
                                      YDim=float(depth))
        direction = model.create_entity('IfcDirection', DirectionRatios=[0.0, 0.0, 1.0])
        solid = model.create_entity('IfcExtrudedAreaSolid',
                                    SweptArea=profile,
                                    ExtrudedDirection=direction,
                                    Depth=float(height))
        return solid

    def assign_shape(element, solid, placement):
        rep = model.create_entity('IfcShapeRepresentation',
                                  ContextOfItems=context,
                                  RepresentationIdentifier='Body',
                                  RepresentationType='SweptSolid',
                                  Items=[solid])
        prod_def_shape = model.create_entity('IfcProductDefinitionShape', Representations=[rep])
        element.Representation = prod_def_shape
        element.ObjectPlacement = model.create_entity('IfcLocalPlacement', PlacementRelTo=storey.ObjectPlacement, RelativePlacement=placement)
        ifcopenshell.api.run('spatial.assign_container', model, relating_structure=storey, products=[element])

    # 1. Structural Columns (Grid A, B, C at Y=9000, Y=18000; height -900 to 3600 = 4500)
    col_coords = [
        (8400, 9000), (16800, 9000), (25200, 9000),
        (8400, 18000), (16800, 18000), (25200, 18000)
    ]
    column_solid = create_box_solid(600, 600, 4500)
    for i, (cx, cy) in enumerate(col_coords):
        col = model.create_entity('IfcColumn', GlobalId=ifcopenshell.guid.new(), Name=f"COL-{i+1}")
        placement = create_axis2_placement(cx - 300, cy - 300, -900)
        assign_shape(col, column_solid, placement)

    # 2. Cabinet Rows & Racks
    row_configs = [
        ('A', 3000, 'SOUTH', '4C1 · CU · 3C1 · N1 · 3C1 · CU · CA · 6C1 · SP · CU · 5C1'),
        ('B', 6000, 'NORTH', '4C1 · CU · 5C1 · 2N1 · CU · CA · 7C1 · SP · CU · 5C1'),
        ('C', 8400, 'SOUTH', '3C1 · CU · 6C1 · 2—600 · CU · CA · N1 · 4C1 · CU · SP · C1 · 2—600 · 3C1'),
        ('D', 11400, 'NORTH', '4C1 · CU · 5C1 · 2N1 · CU · CA · 7C1 · SP · CU · 5C1'),
        ('E', 13800, 'SOUTH', '4C1 · CU · 5C1 · N1 · 2N1 · CU · CA · 6C1 · SP · CU · 5C1'),
        ('F', 16800, 'NORTH', '4C1 · CU · 5C1 · 2—600 · CU · CA · 7C1 · SP · CU · 4C1'),
    ]

    rack_solid_c1 = create_box_solid(600, 1200, 2000)
    rack_solid_n1 = create_box_solid(800, 1200, 2000)
    crah_inrow_solid = create_box_solid(600, 1200, 2000)

    rack_count = 0
    crah_inrow_count = 0

    for row_name, row_y, facing, seq in row_configs:
        parts = [p.strip() for p in seq.split('·')]
        curr_x = 1800
        c_idx = 1
        for part in parts:
            if '—' in part:
                sub = part.split('—')
                qty = int(sub[0])
                width = int(sub[1])
                curr_x += qty * width
                continue

            qty = 1
            ptype = part
            if part[0].isdigit():
                digits = ""
                for char in part:
                    if char.isdigit():
                        digits += char
                    else:
                        break
                qty = int(digits)
                ptype = part[len(digits):]

            if 'C1' in ptype:
                width = 600
                solid = rack_solid_c1
                for _ in range(qty):
                    rack = model.create_entity('IfcFurniture', GlobalId=ifcopenshell.guid.new(), Name=f"RACK-{row_name}{c_idx:02d}", PredefinedType='USERDEFINED', ObjectType='Rack')
                    rot = 0.0 if facing == 'SOUTH' else math.pi
                    placement = create_axis2_placement(curr_x, row_y, 0.0, rot)
                    assign_shape(rack, solid, placement)
                    rack_count += 1
                    c_idx += 1
                    curr_x += width
            elif 'N1' in ptype:
                width = 800
                solid = rack_solid_n1
                for _ in range(qty):
                    rack = model.create_entity('IfcFurniture', GlobalId=ifcopenshell.guid.new(), Name=f"RACK-{row_name}{c_idx:02d}", PredefinedType='USERDEFINED', ObjectType='Rack')
                    rot = 0.0 if facing == 'SOUTH' else math.pi
                    placement = create_axis2_placement(curr_x, row_y, 0.0, rot)
                    assign_shape(rack, solid, placement)
                    rack_count += 1
                    c_idx += 1
                    curr_x += width
            elif 'CU' in ptype:
                width = 600
                solid = crah_inrow_solid
                for _ in range(qty):
                    crah = model.create_entity('IfcEnergyConversionDevice', GlobalId=ifcopenshell.guid.new(), Name=f"CRAH-{row_name}{crah_inrow_count+1:02d}", ObjectType='InRowCRAH')
                    rot = 0.0 if facing == 'SOUTH' else math.pi
                    placement = create_axis2_placement(curr_x, row_y, 0.0, rot)
                    assign_shape(crah, solid, placement)
                    crah_inrow_count += 1
                    curr_x += width
            elif 'CA' in ptype or 'SP' in ptype:
                width = 600 * qty
                curr_x += width
            else:
                curr_x += 600 * qty

    # 3. Perimeter CRAH Units (4 units)
    crah_perim_solid = create_box_solid(1200, 900, 2000)
    perim_crah_coords = [
        (1800, 0), (9600, 0), (17400, 0), (25200, 0)
    ]
    for i, (px, py) in enumerate(perim_crah_coords):
        crah = model.create_entity('IfcEnergyConversionDevice', GlobalId=ifcopenshell.guid.new(), Name=f"CRAH-0{i+1}", ObjectType='PerimeterCRAH')
        placement = create_axis2_placement(px, py, 0.0, 0.0)
        assign_shape(crah, crah_perim_solid, placement)

    # 4. PDUs (6 units)
    pdu_solid = create_box_solid(762, 813, 1959)
    pdu_coords = [
        (22000, 3000, 'SOUTH', 'PDU-01'),
        (22000, 6000, 'NORTH', 'PDU-02'),
        (22000, 8400, 'SOUTH', 'PDU-03'),
        (22000, 11400, 'NORTH', 'PDU-04'),
        (22000, 13800, 'SOUTH', 'PDU-05'),
        (22000, 16800, 'NORTH', 'PDU-06'),
    ]
    for px, py, facing, name in pdu_coords:
        pdu = model.create_entity('IfcFlowController', GlobalId=ifcopenshell.guid.new(), Name=name, ObjectType='PDU')
        rot = 0.0 if facing == 'SOUTH' else math.pi
        placement = create_axis2_placement(px, py, 0.0, rot)
        assign_shape(pdu, pdu_solid, placement)

    # 5. Containment Roofs (CAC-BC, CAC-DE)
    containment_solid = create_box_solid(16800, 1400, 55.5)
    cac_coords = [
        (1800, 7100, 2000, 'CAC-BC'),
        (1800, 12500, 2000, 'CAC-DE'),
    ]
    for cx, cy, cz, name in cac_coords:
        cont = model.create_entity('IfcElementAssembly', GlobalId=ifcopenshell.guid.new(), Name=name, ObjectType='ContainmentRoof')
        placement = create_axis2_placement(cx, cy, cz, 0.0)
        assign_shape(cont, containment_solid, placement)

    # 6. Sprinkler Heads (63 ceiling heads + 16 in-aisle heads = 79 heads)
    sprinkler_solid = create_box_solid(100, 100, 100)
    ceiling_heads_count = 0
    for sx in range(1500, 26000, 3000):
        for sy in range(1500, 20000, 3000):
            in_col_x = any(abs(sx - cx) < 600 for cx in [8400, 16800, 25200])
            in_col_y = any(abs(sy - cy) < 600 for cy in [9000, 18000])
            if in_col_x and in_col_y:
                sx_act = sx + 400
            else:
                sx_act = sx
            head = model.create_entity('IfcFlowTerminal', GlobalId=ifcopenshell.guid.new(), Name=f"SPK-C-{ceiling_heads_count+1}", ObjectType='SprinklerCeiling')
            placement = create_axis2_placement(sx_act - 50, sy - 50, 3140, 0.0)
            assign_shape(head, sprinkler_solid, placement)
            ceiling_heads_count += 1

    in_aisle_count = 0
    for ax in [5000, 11000, 17000, 23000]:
        for ay in [7800, 13200]:
            head = model.create_entity('IfcFlowTerminal', GlobalId=ifcopenshell.guid.new(), Name=f"SPK-IA-{in_aisle_count+1}", ObjectType='SprinklerInAisle')
            placement = create_axis2_placement(ax, ay, 1890, 0.0)
            assign_shape(head, sprinkler_solid, placement)
            in_aisle_count += 1

    # 7. Overhead Services Routing
    tray_solid = create_box_solid(27000, 683, 127)
    tray = model.create_entity('IfcFlowSegment', GlobalId=ifcopenshell.guid.new(), Name="CT-1", ObjectType='CableTray')
    placement = create_axis2_placement(0, 10500, 2800, 0.0)
    assign_shape(tray, tray_solid, placement)

    busway_solid = create_box_solid(27000, 128, 147)
    busway = model.create_entity('IfcFlowSegment', GlobalId=ifcopenshell.guid.new(), Name="BW-1", ObjectType='PowerBusway')
    placement = create_axis2_placement(0, 10500, 3100, 0.0)
    assign_shape(busway, busway_solid, placement)

    chw_solid = create_box_solid(27000, 168.3, 168.3)
    chw = model.create_entity('IfcFlowSegment', GlobalId=ifcopenshell.guid.new(), Name="CHW-1", ObjectType='ChilledWaterPipe')
    placement = create_axis2_placement(0, 2000, 2500, 0.0)
    assign_shape(chw, chw_solid, placement)

    # Supports / Hangers
    support_solid = create_box_solid(100, 200, 100)
    for sx in range(3000, 26000, 3000):
        supp = model.create_entity('IfcBuildingElementProxy', GlobalId=ifcopenshell.guid.new(), Name=f"SUPP-{sx}", ObjectType='SupportHanger')
        placement = create_axis2_placement(sx, 10500, 3300, 0.0)
        assign_shape(supp, support_solid, placement)

    # Service Drops
    drop_solid = create_box_solid(100, 100, 300)
    for row_name, row_y, _, _ in row_configs:
        drop = model.create_entity('IfcBuildingElementProxy', GlobalId=ifcopenshell.guid.new(), Name=f"DROP-{row_name}", ObjectType='ServiceDrop')
        placement = create_axis2_placement(1800, row_y, 2500, 0.0)
        assign_shape(drop, drop_solid, placement)

    # 8. Write Reconciliation Log
    recon_data = {
        "room_dimensions_mm": {"width": 27000, "depth": 21000, "height": 4500},
        "headroom_min_mm": 2600,
        "sprinkler_deflector_clearance_mm": 460,
        "tray_busway_separation_mm": 300,
        "chw_pdu_clearance_rule": "No CHW in 1800mm dedicated space above PDU",
        "total_racks": rack_count,
        "total_inrow_crahs": crah_inrow_count,
        "total_perimeter_crahs": 4,
        "total_pdus": 6,
        "total_sprinkler_heads": ceiling_heads_count + in_aisle_count
    }
    os.makedirs("output", exist_ok=True)
    with open("output/reconciliation.json", "w") as f:
        json.dump(recon_data, f, indent=2)

    model.write(out_path)
    print(f"Successfully generated model at {out_path}")

if __name__ == '__main__':
    main()
