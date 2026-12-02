import re

with open("mailbox.txt", encoding="utf-8", errors="ignore") as f:
    text = f.read()

revisions = sorted(set(re.findall(r"^Details:.*?r(\d+)", text, re.MULTILINE)))
result = "\n".join(revisions)

with open("output.txt", "w", encoding="utf-8") as out:
    out.write(result + ("\n" if result else ""))

print(result)
