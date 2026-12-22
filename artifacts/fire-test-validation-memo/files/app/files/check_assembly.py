import pypdf, docx, email
from email import policy

def read_pdf(path):
    reader = pypdf.PdfReader(path)
    return "\n".join([p.extract_text() for p in reader.pages])

print("=== Ironwood Certification Memo ===")
print(read_pdf("Projects/CFDME-2025-041_Ocotillo_WUI/Validation/Ironwood_certification_memo_20250929.pdf"))

print("=== Red Butte Report (Sections 2 & 5 & 6) ===")
text = read_pdf("Projects/CFDME-2025-041_Ocotillo_WUI/Validation/RedButte_E119_test_report_20250924.pdf")
print(text[text.find('2. SPECIMEN DESCRIPTION'):text.find('7. INSTRUMENTATION CALIBRATION CERTIFICATES')])

print("=== Buckhalter Geometry revD email ===")
with open("Projects/CFDME-2025-041_Ocotillo_WUI/Correspondence/20251009_Buckhalter_geometry_revD.eml", 'r', encoding='utf-8', errors='ignore') as f:
    print(f.read())
