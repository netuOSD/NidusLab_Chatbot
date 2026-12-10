
import json
from pathlib import Path

with open("extracted/tables.json", "r", encoding="utf-8") as file:
    tables = json.load(file)

for i, table in enumerate(tables, start=1):
    data = table.get("data", [])
    
    title = ""
    if data and data[0]:
        title = str(data[0][0]).replace("\n", " ")

    rows = len(data)
    columns = max((len(row) for row in data), default=0)

    print(
        f"{i}. Page: {table['page']} | "
        f"Title: {title[:100]} | "
        f"Rows: {rows} | Columns: {columns}"
    )
