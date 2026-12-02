import re

with open("mailbox.txt", encoding="utf-8", errors="ignore") as f:
    text = f.read()

smtp_ids = sorted(set(re.findall(r"\bid\s+([A-Za-z0-9]{8,20})\b", text)))
result = "\n".join(smtp_ids)

with open("output.txt", "w", encoding="utf-8") as out:
    out.write(result + ("\n" if result else ""))

print(result)
