with open('detailed_output.txt', 'r') as f:
    text = f.read()

# Let's inspect parts of detailed_output.txt
parts = text.split("=== ")
for p in parts:
    if not p.strip(): continue
    lines = p.split("\n")
    title = lines[0]
    content = "\n".join(lines[1:])
    print(f"=============================\n{title}\n=============================")
    print(content[:2000]) # first 2000 chars
    if len(content) > 2000:
        print("... [truncated] ...")
