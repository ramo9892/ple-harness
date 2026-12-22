import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

doc = Document()

# Page setup - 1 inch margins
sections = doc.sections
for section in sections:
    section.top_margin = Inches(1.0)
    section.bottom_margin = Inches(1.0)
    section.left_margin = Inches(1.0)
    section.right_margin = Inches(1.0)

# Styles
normal_style = doc.styles['Normal']
normal_style.font.name = 'Calibri'
normal_style.font.size = Pt(11)
normal_style.font.color.rgb = RGBColor(51, 51, 51)

def add_title(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(4)
    run = p.add_run(text)
    run.font.name = 'Calibri'
    run.font.size = Pt(18)
    run.font.bold = True
    run.font.color.rgb = RGBColor(31, 78, 121) # Navy

def add_heading1(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(14)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(text)
    run.font.name = 'Calibri'
    run.font.size = Pt(14)
    run.font.bold = True
    run.font.color.rgb = RGBColor(31, 78, 121)

def add_heading2(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(text)
    run.font.name = 'Calibri'
    run.font.size = Pt(12)
    run.font.bold = True
    run.font.color.rgb = RGBColor(89, 89, 89)

def add_p(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.line_spacing = 1.15
    run = p.add_run(text)
    run.font.name = 'Calibri'
    run.font.size = Pt(11)
    return p

# Title & Metadata
add_title("MEMORANDUM")

meta_table = doc.add_table(rows=6, cols=2)
meta_table.alignment = WD_TABLE_ALIGNMENT.CENTER
meta_data = [
    ("TO:", "Marguerite Falk, PE — Technical Director & Reviewing Engineer"),
    ("FROM:", "Gordon Selby, PE — Principal Engineer (AZ PE #48213)"),
    ("DATE:", "October 10, 2025"),
    ("PROJECT:", "CFDME-2025-041 — Ocotillo WUI Wildfire, Phase 1"),
    ("SUBJECT:", "E119 Companion Simulation Validation Memorandum & Section 7 Closure"),
    ("STATUS:", "Formal Working Record / QA Validation Record")
]
for i, (k, v) in enumerate(meta_data):
    row = meta_table.rows[i]
    cell_k, cell_v = row.cells[0], row.cells[1]
    cell_k.width = Inches(1.2)
    cell_v.width = Inches(5.3)
    p_k = cell_k.paragraphs[0]
    r_k = p_k.add_run(k)
    r_k.bold = True
    r_k.font.size = Pt(10)
    p_v = cell_v.paragraphs[0]
    r_v = p_v.add_run(v)
    r_v.font.size = Pt(10)
    set_cell_margins(cell_k, top=60, bottom=60, left=60, right=60)
    set_cell_margins(cell_v, top=60, bottom=60, left=60, right=60)

doc.add_paragraph().paragraph_format.space_after = Pt(6)

# Section 1
add_heading1("1. Executive Summary & Direct Answer")
add_p("This memorandum provides the definitive validation evaluation of the E119 companion simulation for Ocotillo Additive Structures (OAS) project CFDME-2025-041, satisfying the requirements for Section 7 of the Phase 1 Report rev B. Working strictly from data available on the file server as of October 10, 2025—including the companion simulation run (E119_companion_sim_results.csv), the Red Butte Fire & Materials Testing report (RBFMT-25-0918), the Ironwood Fire Protection Engineering certification memo (IWFPE-CERT-25-0374), the client transmittal of amended burn figures (burn_data_original_vs_revised.csv), and the dimensioned assembly drawing (OAS_wall_assembly_section.png)—this analysis evaluates the simulation against Firm Validation Procedure rev 2 (CFDME-QA-VAL-002).")
add_p("Direct answer for launch materials: The E119 companion simulation did NOT validate under the firm's QA procedure. The prediction error E = +13 min exceeds the primary acceptance criterion of ±11.8 min (10% of D) and also exceeds the combined validation uncertainty u_val = ±9 min. Consequently, the simulation result cannot be characterized as 'validated against the certified test' in launch materials, and Section 7 of the Phase 1 Report cannot close with an unqualified validation claim. However, Section 7 can now be populated with the required numerical rollup (S = 131 min, D = 118 min, E = +13 min, u_val = ±9 min), allowing Reviewing Engineer Marguerite Falk, PE, to close Item 6 of the Peer Review Checklist.")

# Section 2
add_heading1("2. Assembly Verification (Run vs. Certification)")
add_p("The simulation run documented in E119_companion_sim_results.csv was performed on geometry revision OAS-WUI-01_revC. This assembly is precisely the one covered by the Ironwood certification (IWFPE-CERT-25-0374) and the Red Butte test report (RBFMT-25-0918).")
add_p("This conclusion rests on an exact verification of the physical and geometric parameters across all three records: each concrete leaf thickness is 50 mm (siliceous aggregate); the open-air cavity width is 205 mm (with no fill, insulation, or fire-stop); the overall specimen thickness is 305 mm; and the wall ties consist of continuous 9-gauge (3.8 mm diameter) galvanized steel truss-type (triangular zigzag) ties spaced at 600 mm o.c. with 25 mm embedment into each leaf. The drawing OAS_wall_assembly_section.png (bearing drawing-side identifier OAS-WA-305mm-DW) depicts this exact 305 mm double-wythe section. (Note: While client correspondence from Trevor Buckhalter on October 9, 2025 transmitted geometry revision OAS-WUI-01_revD—which added a 610 mm continuous hollow parapet with a 50 mm coping cap and 25 mm drip overhang—the companion run and certification apply strictly to the base 3.05 m × 3.05 m wall, designated OAS-WUI-01_revC).")

# Section 3
add_heading1("3. Governing Criterion, Simulation Prediction, and Experimental Value")
add_p("Per ASTM E119 and the Red Butte test report, two thermal-transmission criteria govern unexposed-face performance: the nine-thermocouple average rise criterion (139 °C / 250 °F rise above initial ambient) and the single-point rise criterion (181 °C / 325 °F rise above initial ambient). The earlier of the two governs.")
add_p("In the certified test of record (Red Butte RBFMT-25-0918 / Ironwood IWFPE-CERT-25-0374), the single-point criterion reached 181 °C rise first at 118 min at thermocouple 6 (positioned directly opposite a horizontal course of the 3.8 mm steel wall ties). The average criterion was reached later at 163 min. Thus, the governing experimental value adopted is D = 118 min.")
add_p("In the companion simulation run (E119_companion_sim_results.csv), the simulated maximum unexposed-surface temperature (T_unexposed_max_C) reaches the single-point threshold of 202.1 °C absolute (181.1 °C rise above the 21.0 °C initial ambient) at 131 min. Thus, the simulation prediction stands as S = 131 min.")

# Section 4
add_heading1("4. Disposition on Bianca's Amended Figure")
add_p("Bianca Rennert's email of October 9, 2025 and associated CSV file propose a revised single-point endurance of D = 129 min, based on a post-test calibration correction applied to thermocouple 6 after consultation with their thermocouple vendor.")
add_p("Under Firm Validation Procedure rev 2 (Section 6, 'Source of D'), client-amended values are strictly inadmissible as D unless backed by three mandatory forms of documentation: (1) a reissued report from the testing laboratory of record (Red Butte) bearing an amendment sequence (e.g., '-R1') and signed by an authorized signatory, (2) an official calibration certificate covering the instrument and revision, and (3) an explicit statement in the reissued report that the revised value supersedes the original. Bianca's transmittal is a polite client-side communication, but it is not an authorized laboratory revision. Therefore, Bianca's figure of 129 min is rejected for use as D. The certified value of D = 118 min stands.")

# Section 5
add_heading1("5. Validation Arithmetic, Uncertainty, Acceptance Criterion, and Error Comparison")
add_p("In accordance with Firm Validation Procedure rev 2 (Sections 3 through 5), the validation results are structured as follows:")

val_table = doc.add_table(rows=6, cols=3)
val_table.alignment = WD_TABLE_ALIGNMENT.CENTER
val_headers = ["Parameter / Metric", "Value & Units", "Source / Basis"]
for j, h in enumerate(val_headers):
    cell = val_table.rows[0].cells[j]
    p = cell.paragraphs[0]
    r = p.add_run(h)
    r.bold = True
    r.font.size = Pt(10)
    set_cell_margins(cell, top=80, bottom=80, left=80, right=80)

val_rows = [
    ("Simulation Prediction (S)", "131 min", "E119 companion run (E119_companion_sim_results.csv)"),
    ("Certified Experimental Value (D)", "118 min", "Red Butte test report RBFMT-25-0918 §5.3 / Ironwood cert §2"),
    ("Model Error (E = S - D)", "+13 min", "Procedure rev 2 §3 (positive sign denotes over-prediction)"),
    ("Validation Uncertainty (u_val)", "±9 min", "Procedure rev 2 §4 (RSS: u_num=±4, u_inp=±6, u_exp=±5)"),
    ("Acceptance Criterion (|E| ≤ 10% of D)", "±11.8 min (106.2 min to 129.8 min)", "Procedure rev 2 §5 (10% of 118 min)")
]

for i, row_data in enumerate(val_rows):
    row = val_table.rows[i+1]
    for j, val in enumerate(row_data):
        cell = row.cells[j]
        p = cell.paragraphs[0]
        r = p.add_run(val)
        r.font.size = Pt(10)
        set_cell_margins(cell, top=60, bottom=60, left=60, right=60)

doc.add_paragraph().paragraph_format.space_after = Pt(6)

add_p("Error Comparison and Acceptance Decision:")
add_p("1. Comparison against Primary Acceptance Criterion: The absolute error is |E| = 13 min, while the allowable acceptance limit is 0.10 × D = 11.8 min. Because |E| (13 min) > 11.8 min, the primary 10% criterion is NOT met.")
add_p("2. Comparison against Validation Uncertainty: The validation uncertainty is u_val = ±9 min. Because |E| (13 min) > u_val (9 min), the discrepancy exceeds the combined noise floor of the simulation, numerical discretization, input parameters, and experimental measurement. It is formally resolved as an actionable model error.")
add_p("3. Largest Prediction Clearing Criterion: The maximum simulation prediction S that would have satisfied the 10% acceptance criterion (|E| ≤ 11.8 min) is S_max = D + 11.8 min = 129.8 min (or 129 min when expressed to the nearest whole minute).")

# Section 6
add_heading1("6. Diagnostic Comparisons: Criteria Separation and Thermal Bridging")
add_p("To diagnose model behavior, two comparative metrics were evaluated between the physical test and the companion simulation:")
add_p("1. Criteria Separation (Time Delta): In the physical test, the single-point criterion (118 min) and the average unexposed-face criterion (163 min) were separated by 163 min - 118 min = 45 min. In the companion simulation, the single-point criterion (131 min) and average criterion (177 min) are separated by 177 min - 131 min = 46 min. The separation between the two endpoints is virtually identical (45 min vs. 46 min, a 1 min difference). This confirms that the transient thermal diffusion rate and bulk-to-bridge propagation dynamics through the 305 mm double-wythe concrete wall are captured with high fidelity by the model, even though the absolute time levels are shifted upward by 13 min.")
add_p("2. Thermal Bridging Delta (Governing Point above Nine-Point Mean): In the physical test at governance (t = 118 min), thermocouple 6 (over the steel tie) recorded a rise of 181 °C, while the nine-thermocouple mean rise stood at approximately 96 °C, a difference of 181 °C - 96 °C = 85 °C. In the simulation run at governance (t = 131 min), the maximum unexposed temperature (T_unexposed_max_C) reached 202.1 °C absolute (181.1 °C rise) while the nine-point mean (T_unexposed_avg_C) stood at 110.9 °C absolute (89.9 °C rise), a difference of 202.1 °C - 110.9 °C = 91.2 °C (or 91 °C). The thermal bridging differential is slightly more pronounced in the simulation (91.2 °C) than in the test (85 °C), indicating that the local steel-tie thermal bridge heat transfer coefficient or contact resistance in the model is slightly under-estimated.")

# Section 7
add_heading1("7. Model Rework, Phase 1 Implications, and QA Status")
add_p("Where Rework Belongs: Because the discrepancy |E| = 13 min exceeds both the acceptance criterion and u_val, model rework is required. The rework belongs in the through-wall conjugate thermal treatment and steel-tie boundary representation (Modeling Standard rev 4 §6), specifically refining the effective thermal conductivity, contact resistance, and geometry representation of the 3.8 mm truss-type steel wall ties.")
add_p("Whether Rework Has Started: Review of project tracking files (CFDME-2025-041_budget_tracker.xlsx, change order log, and correspondence) confirms that no rework on the thermal tie model has been initiated or authorized to date. Peer review items 2, 3, 4, 5, 7, and 9 remain open.")
add_p("Implications for Phase 1: The failure of the E119 companion simulation to validate means that while the wildfire fluid-flow matrix (§3.1) and structural wind-load case (§3.2) proceed independently, the thermal-transmission response of the wall assembly cannot be signed off as validated under Validation Procedure rev 2. Section 7 of the Phase 1 Report rev B must document the failure ($E = +13 \pm 9\text{ min}$) rather than an unqualified validation claim. Reviewing Engineer Marguerite Falk, PE, cannot release the Phase 1 Report until the thermal tie model is reworked and re-evaluated, or a formal waiver is executed.")

# Section 8
add_heading1("8. Wildfire Claim Boundary, Gap Closure, and Rating Impact")
add_p("Wildfire Claim Boundary: This validation exercise establishes model fidelity exclusively against a standardized, repeatable ASTM E119 furnace exposure for the OAS-WUI-01_revC assembly. Per Validation Procedure rev 2 (§7) and Ironwood certification (§5.2), E119 is a compartment-fire rating standard and NOT a wildfire performance prediction. E119 does not account for wind-driven radiant/convective heat loading, transient flame tilt, spatial fuel heterogeneity, or firebrand deposition characteristic of an advancing Sonoran Desert buffelgrass wildfire in Avra Valley.")
add_p("Closing the Gap: Closing the gap between E119 furnace validation and WUI wildfire prediction requires confirmatory physical testing under representative wildfire exposure conditions (such as the scheduled Red Butte confirmatory WUI window on October 27, 2025). Any future wildfire comparison must be reported in strict numerical accordance with Procedure rev 2: expressed as E ± u_val with explicit units, retaining sign, and citing the governing physical test report.")
add_p("Impact of Bianca's Figure & Authority: If Bianca Rennert's proposed figure (D = 129 min) were ever substantiated through an official reissued test report from Red Butte with a calibration amendment, it would clear the 2-hour rating threshold (120 min), potentially upgrading the certified rating from 1-hour (60 min) to 2-hour (120 min). However, neither Ocotillo marketing nor CFDME engineering is entitled to act on or alter certified ratings. Rating certification is reserved exclusively to the fire-protection professional engineer of record (Ironwood FPE / Marla Kettering, PE).")
add_p("Stamp Language: The firm's deliverable shall carry the standard stamp block:")
add_p("   'CFD thermal analysis only. Fire-resistance rating certified separately by others.'")
add_p("Checklist Disposition: This validation memorandum and its populated Section 7 allow Reviewing Engineer Marguerite Falk, PE, to formally close Item 6 of the Peer Review Checklist ('Validation reported as E ± u_val against acceptance criterion, NOT yes/no'). Items 2, 3, 4, 5, 7, and 9 remain open pending completion of remaining review tasks.")

# Section 9
add_heading1("9. Short Paragraph for Bianca (Send Today)")
add_p("For transmission to Bianca Rennert today, Gordon Selby may use the following concise paragraph:")
add_p("   'Bianca — We have completed the formal validation review of the E119 companion simulation against the Red Butte certified test report (RBFMT-25-0918) and our QA procedure. The simulation predicts a single-point endurance of S = 131 min against the certified experimental value of D = 118 min, yielding a model error of E = +13 min with a validation uncertainty of u_val = ±9 min. Because the error exceeds our 10% acceptance threshold (±11.8 min), firm QA procedure prohibits describing the simulation as \"validated\" against the test in launch materials. However, Section 7 of the Phase 1 report is now fully populated with these required numerical metrics. For rating upgrades (such as moving toward a 2-hour figure), any revision to the 118 min certified baseline must come directly from Red Butte and Ironwood FPE as an authorized reissued report; our team stands ready to support those discussions once lab documentation is available.'")

doc.save("output/CFDME-2025-041_validation_memo.docx")
print("Successfully generated output/CFDME-2025-041_validation_memo.docx")
