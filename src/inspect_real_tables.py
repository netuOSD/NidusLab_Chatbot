
import json

with open("extracted/tables.json", "r", encoding="utf-8") as file:
    tables = json.load(file)

for i, table in enumerate(tables, start=1):
    data = table.get("data", [])
    title = str(data[0][0]) if data and data[0] else ""

    if "ChapterSummary" in title or "WorkedExample" in title:
        continue

    print("\n" + "=" * 60)
    print("Record:", i)
    print("PDF Page:", table["page"])
    print("Extracted Data:")
    print(json.dumps(data, ensure_ascii=False, indent=2))
