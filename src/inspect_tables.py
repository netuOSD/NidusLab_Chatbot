
import json
from pathlib import Path

file_path = Path("extracted/tables.json")

with open(file_path, "r", encoding="utf-8") as file:
    tables = json.load(file)

print("Total extracted tables:", len(tables))
print("\nFirst 3 table records:\n")

for index, table in enumerate(tables[:3], start=1):
    print(f"\n--- Table Record {index} ---")
    print(json.dumps(table, ensure_ascii=False, indent=2))
