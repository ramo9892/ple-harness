import docx

doc = docx.Document("output/CFDME-2025-041_validation_memo.docx")
print(f"Total paragraphs: {len(doc.paragraphs)}")
print(f"Total tables: {len(doc.tables)}")
for i, p in enumerate(doc.paragraphs[:15]):
    print(f"P{i}: {p.text}")
