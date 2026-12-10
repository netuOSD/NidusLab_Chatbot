
from pathlib import Path
import json

BASE_DIR = Path(__file__).resolve().parent.parent
EXTRACTED_DIR = BASE_DIR / "extracted"

JSON_FILE = EXTRACTED_DIR / "clean_figures.json"
OUTPUT_FILE = EXTRACTED_DIR / "figure_data.json"

with open(JSON_FILE, "r", encoding="utf-8") as file:
    figures = json.load(file)

figure_data = []

for figure in figures:
    figure_number = figure["figure_number"]
    page_number = figure["page"]

    image_name = image_name = figure_number.rstrip(".").replace(" ", "_") + ".png"
    image_path = EXTRACTED_DIR / "figure_images" / image_name

    figure_data.append({
        "figure_number": figure_number,
        "page": page_number,
        "caption": figure.get("caption", ""),
        "image_path": str(image_path),
        "description": ""
    })

with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
    json.dump(figure_data, file, indent=4, ensure_ascii=False)

print("Figure data preparation completed.")
print("Total figures:", len(figure_data))
print("Saved to:", OUTPUT_FILE)
