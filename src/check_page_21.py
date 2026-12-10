
import json

# Check figures on page 21
with open("extracted/figure_data.json", "r", encoding="utf-8") as file:
    figures = json.load(file)

print("FIGURES ON PAGE 21:")
for figure in figures:
    if figure["page"] == 21:
        print("Number:", figure["figure_number"])
        print("Caption:", figure["caption"])
        print("Description:", figure["description"][:500])
        print("-" * 40)

# Check extracted content on page 21
with open("extracted/tables.json", "r", encoding="utf-8") as file:
    tables = json.load(file)

print("\nPAGE 21 EXTRACTED RECORDS:")
for record in tables:
    if record["page"] == 21:
        print("Record title:", record["data"][0][0])
        print("Content:", record["data"])
        print("-" * 40)

