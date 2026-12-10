
import re
import json
from pathlib import Path

input_path = Path("extracted/pages.txt")
output_path = Path("extracted/real_tables.json")

text = input_path.read_text(encoding="utf-8")

pattern = re.compile(
    r"(Table\s+(?:\d+\.\d+\.\d+|A\.\d+\.\d+)\.)"
)

matches = list(pattern.finditer(text))
tables = []

for i, match in enumerate(matches):
    start = match.start()

    if i + 1 < len(matches):
        end = matches[i + 1].start()
    else:
        end = len(text)

    content = text[start:end].strip()

    page_matches = list(
        re.finditer(
            r"===== PDF PAGE (\d+) =====",
            text[:start]
        )
    )

    page = (
        int(page_matches[-1].group(1))
        if page_matches
        else None
    )

    tables.append({
        "label": match.group(1),
        "page": page,
        "content": content[:4000]
    })

with open(output_path, "w", encoding="utf-8") as file:
    json.dump(tables, file, ensure_ascii=False, indent=2)

print("Table extraction completed!")
print("Total table records:", len(tables))
print("Saved:", output_path)
