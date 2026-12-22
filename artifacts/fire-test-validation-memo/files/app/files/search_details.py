with open('detailed_output.txt', 'r') as f:
    text = f.read()

# Let's write a python script to inspect sections of interest
import re

print("--- Section 7 or Validation in Phase 1 Report ---")
match = re.search(r'(7\.[\s\S]*?)(?=\n[1-9]\.|$)', text)
if match:
    print(match.group(1)[:3000])

print("--- Validation Procedure Sections ---
print(text[text.find('=== Validation Procedure ==='):text.find('=== Validation Procedure ===') + 4000])
