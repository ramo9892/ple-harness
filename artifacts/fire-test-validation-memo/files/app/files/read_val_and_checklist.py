import pypdf, docx

def get_pdf_full(path):
    reader = pypdf.PdfReader(path)
    return "\n".join([f"--- Page {i+1} ---\n" + p.extract_text() for i, p in enumerate(reader.pages)])

print("=== VALIDATION PROCEDURE FULL ===")
print(get_pdf_full("Firm/QA/CFDME_Validation_Procedure_rev2.pdf"))

print("=== PEER REVIEW CHECKLIST FULL ===")
doc = docx.Document("Firm/QA/Reviews/CFDME-2025-041_peer_review_checklist.docx")
for i, p in enumerate(doc.paragraphs):
    print(f"P{i}: {p.text}")
for t_idx, table in enumerate(doc.tables):
    print(f"Table {t_idx}:")
    for row in table.rows:
        print([c.text.strip() for c in row.cells])
