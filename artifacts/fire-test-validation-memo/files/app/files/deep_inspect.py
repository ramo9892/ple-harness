import pypdf, docx, pandas as pd

def inspect_pdf(path):
    print(f"--- PDF: {path} ---")
    reader = pypdf.PdfReader(path)
    for i, page in enumerate(reader.pages):
        print(f"Page {i+1}:\n{page.extract_text()}")

def inspect_docx(path):
    print(f"--- DOCX: {path} ---")
    doc = docx.Document(path)
    for p in doc.paragraphs:
        if p.text.strip():
            print(p.text)
    for t in doc.tables:
        for row in t.rows:
            print([c.text.strip() for c in row.cells])

inspect_pdf("Firm/QA/CFDME_Validation_Procedure_rev2.pdf")
inspect_pdf("Projects/CFDME-2025-041_Ocotillo_WUI/Validation/RedButte_E119_test_report_20250924.pdf")
inspect_pdf("Projects/CFDME-2025-041_Ocotillo_WUI/Validation/Ironwood_certification_memo_20250929.pdf")
inspect_docx("Firm/QA/Reviews/CFDME-2025-041_peer_review_checklist.docx")
inspect_docx("Projects/CFDME-2025-041_Ocotillo_WUI/Reports/CFDME-2025-041_Phase1_report_revB.docx")
inspect_docx("Projects/CFDME-2025-041_Ocotillo_WUI/Reports/CFDME-2025-041_interim_summary_draft.docx")

print("--- E119 companion sim results ---")
print(pd.read_csv("Projects/CFDME-2025-041_Ocotillo_WUI/Validation/E119_companion_sim_results.csv"))

print("--- Burn data original vs revised ---")
print(pd.read_csv("Projects/CFDME-2025-041_Ocotillo_WUI/Validation/burn_data_original_vs_revised.csv"))
