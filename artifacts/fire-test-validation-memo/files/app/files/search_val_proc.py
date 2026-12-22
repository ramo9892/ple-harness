with open('val_proc_full.txt', 'r') as f:
    text = f.read()

import re
print("--- Sections 4, 5, 6, 7, 8 of Validation Procedure ---")
print(text[text.find('4. Uncertainty Build-Up'):])
