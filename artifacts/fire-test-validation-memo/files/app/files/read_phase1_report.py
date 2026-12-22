import docx

doc = docx.Document("Projects/CFDME-2025-041_Ocotillo_WUI/Reports/CFDME-2025-041_Phase1_report_revB.docx")
for i, p in enumerate(doc.paragraphs):
    print(f"[{i}] {p.text}")
