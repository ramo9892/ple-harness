import pypdf, docx

def get_docx_text(path):
    doc = docx.Document(path)
    return "\n".join([p.text for p in doc.paragraphs if p.text.strip()])

print("=== Phase 1 Report rev B ===")
print(get_docx_text("Projects/CFDME-2025-041_Ocotillo_WUI/Reports/CFDME-2025-041_Phase1_report_revB.docx"))

print("\n=== Interim Summary Draft ===")
print(get_docx_text("Projects/CFDME-2025-041_Ocotillo_WUI/Reports/CFDME-2025-041_interim_summary_draft.docx"))

def get_pdf_text(path):
    reader = pypdf.PdfReader(path)
    return "\n".join([p.extract_text() for p in reader.pages])

print("\n=== Red Butte Test Report ===")
print(get_pdf_text("Projects/CFDME-2025-041_Ocotillo_WUI/Validation/RedButte_E119_test_report_20250924.pdf"))

print("\n=== Ironwood Certification Memo ===")
print(get_pdf_text("Projects/CFDME-2025-041_Ocotillo_WUI/Validation/Ironwood_certification_memo_20250929.pdf"))

print("\n=== Validation Procedure ===")
print(get_pdf_text("Firm/QA/CFDME_Validation_Procedure_rev2.pdf"))

print("\n=== Peer Review Checklist ===")
print(get_docx_text("Firm/QA/Reviews/CFDME-2025-041_peer_review_checklist.docx"))
