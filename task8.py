import re

with open("mailbox.txt", encoding="utf-8", errors="ignore") as f:
    text = f.read()

esmtp_ids = sorted(set(re.findall(r"\bwith\s+ESMTP\s+id\s+([A-Za-z0-9._-]+)", text)))
result = "\n".join(esmtp_ids)

with open("output.txt", "w", encoding="utf-8") as out:
    out.write(result + ("\n" if result else ""))

print(result)
