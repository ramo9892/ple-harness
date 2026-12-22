with open('parsed_output.txt', 'r') as f:
    content = f.read()

files = [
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

parts = content.split("================================================================================\nFILE: ")
for part in parts[1:]:
    lines = part.split("\n")
    fname = lines[0]
    text = "\n".join(lines[1:])
    print(f"*** {fname} (Length: {len(text)}) ***")
    print(text[:1500]) # print first 1500 chars of each
    print("="*40)
