with open('val_checklist_output.txt', 'r') as f:
    text = f.read()
print(text[:4000])
print("\n" + "="*40 + "\n")
print(text[4000:8000])
print("\n" + "="*40 + "\n")
print(text[8000:12000])
print("\n" + "="*40 + "\n")
print(text[12000:])
