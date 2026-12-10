
from pathlib import Path
import json

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "extracted" / "figure_captions.json"
OUTPUT_FILE = BASE_DIR / "extracted" / "clean_figures.json"

with open(INPUT_FILE, "r", encoding="utf-8") as file:
    figures = json.load(file)

# Remove incomplete Figure 3.3 reference
clean_figures = [
    figure for figure in figures
    if figure["figure_number"].rstrip(".") != "Figure 3.3"
]

with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
    json.dump(
        clean_figures,
        file,
        indent=2,
        ensure_ascii=False
    )

print("Figure cleaning completed.")
print("Original records:", len(figures))
print("Clean records:", len(clean_figures))

for figure in clean_figures:
    print(
        figure["figure_number"],
        "| Page:",
        figure["page"]
    )
