
import json

file_path = "extracted/figure_data.json"

with open(file_path, "r", encoding="utf-8") as file:
    figures = json.load(file)

for figure in figures:
    if figure["figure_number"] == "Figure 3.4.1.":
        figure["caption"] = (
            "As complexity grows, bias falls and variance rises. "
            "Error on new data is lowest in between."
        )
        print("Caption corrected:", figure["figure_number"])

with open(file_path, "w", encoding="utf-8") as file:
    json.dump(figures, file, ensure_ascii=False, indent=2)

print("Figure data saved successfully.")
