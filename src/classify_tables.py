
import json
from pathlib import Path
from collections import Counter

input_path = Path("extracted/tables.json")
output_path = Path("extracted/tables_review.json")

with open(input_path, "r", encoding="utf-8") as file:
    tables = json.load(file)

results = []

for item in tables:
    page = item.get("page", 0)
    data = item.get("data", [])

    content = " ".join(
        str(cell)
        for row in data
        for cell in row
    ).lower()

    if "chaptersummary" in content:
        category = "chapter_summary"

    elif "workedexample" in content:
        category = "worked_example"

    elif page in [18, 21, 25, 27, 39, 45] and (
        page == 25
        or (page == 18 and "bias2" in content)
        or page == 21
        or (page == 27 and "training loss" in content)
        or (page == 39 and "sigmoid" in content)
        or (page == 45 and "cumulative" in content)
    ):
        category = "figure_artifact"

    elif not content.strip():
        category = "empty_or_unreadable"

    else:
        category = "candidate_table"

    results.append({
        "page": page,
        "table_number": item.get("table_number"),
        "category": category,
        "data": data
    })

with open(output_path, "w", encoding="utf-8") as file:
    json.dump(results, file, ensure_ascii=False, indent=2)

counts = Counter(item["category"] for item in results)

print("Classification completed!")
print("Total records:", len(results))

for category, count in counts.items():
    print(category, ":", count)

print("Saved:", output_path)
