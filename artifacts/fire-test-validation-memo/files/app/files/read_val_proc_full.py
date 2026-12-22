import pypdf

reader = pypdf.PdfReader("Firm/QA/CFDME_Validation_Procedure_rev2.pdf")
for i, page in enumerate(reader.pages):
    print(f"=== Validation Procedure Page {i+1} ===")
    print(page.extract_text())
