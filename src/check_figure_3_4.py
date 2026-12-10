
import json

with open("extracted/figure_data.json", "r", encoding="utf-8") as file:
    figures = json.load(file)

for figure in figures:
    if figure["figure_number"] == "Figure 3.4.1.":
        print("Figure:", figure["figure_number"])
        print("Page:", figure["page"])
        print("Caption:", figure["caption"])
        print("Description:", figure["description"])
