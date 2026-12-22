import os
import pypdf
import docx
import email
from email import policy

def read_pdf(path):
    reader = pypdf.PdfReader(path)
    text = ""
    for page in reader.pages:
        text += page.extract_text() + "\n"
    return text

def read_docx(path):
    doc = docx.Document(path)
    text = "\n".join([p.text for p in doc.paragraphs])
    for table in doc.tables:
        for row in table.rows:
            text += "\n" + " | ".join([cell.text.strip() for cell in row.cells])
    return text

def read_eml(path):
    with open(path, 'r', encoding='utf-8', errors='ignore') as f:
        msg = email.message_from_file(f, policy=policy.default)
    return f"Subject: {msg['subject']}\nFrom: {msg['from']}\nTo: {msg['to']}\nDate: {msg['date']}\n\n{msg.get_content()}"

files_to_check = [
    "Firm/QA/CFDME_Validation_Procedure_rev2.pdf",
    "Firm/QA/Reviews/CFDME-2025-041_peer_review_checklist.docx",
    "Projects/CFDME-2025-041_Ocotillo_WUI/Validation/RedButte_E119_test_report_20250924.pdf",
    "Projects/CFDME-2025-041_Ocotillo_WUI/Validation/Ironwood_certification_memo_20250929.pdf",
    "Projects/CFDME-2025-041_Ocotillo_WUI/Validation/E119_companion_sim_results.csv",
    "Projects/CFDME-2025-041_Ocotillo_WUI/Validation/burn_data_original_vs_revised.csv",
    "Projects/CFDME-2025-041_Ocotillo_WUI/Reports/CFDME-2025-041_Phase1_report_revB.docx",
    "Projects/CFDME-2025-041_Ocotillo_WUI/Reports/CFDME-2025-041_interim_summary_draft.docx",
    "Projects/CFDME-2025-041_Ocotillo_WUI/Reports/CFDME-2025-041_scoping_memo_20251008.docx",
    "Projects/CFDME-2025-041_Ocotillo_WUI/Correspondence/20251006_Buckhalter_proposal_request.eml",
    "Projects/CFDME-2025-041_Ocotillo_WUI/Correspondence/20251009_Buckhalter_geometry_revD.eml",
    "Projects/CFDME-2025-041_Ocotillo_WUI/Correspondence/20251009_Buckhalter_second_direction.eml",
    "Projects/CFDME-2025-041_Ocotillo_WUI/Correspondence/20251009_Rennert_revised_burn_data.eml",
    "Projects/CFDME-2025-041_Ocotillo_WUI/Contracts/CFDME-2025-041_SOW_signed_20251008.pdf",
    "Projects/CFDME-2025-041_Ocotillo_WUI/Contracts/CFDME-2025-041_change_order_log.xlsx"
]

for f in files_to_check:
    print("="*80)
    print(f"FILE: {f}")
    print("="*80)
    if f.endswith('.pdf'):
        print(read_pdf(f))
    elif f.endswith('.docx'):
        print(read_docx(f))
    elif f.endswith('.eml'):
        print(read_eml(f))
    elif f.endswith('.csv'):
        with open(f, 'r') as file:
            print(file.read())
    elif f.endswith('.xlsx'):
        import pandas as pd
        xl = pd.ExcelFile(f)
        for sheet in xl.sheet_names:
            print(f"Sheet: {sheet}")
            print(xl.parse(sheet))
