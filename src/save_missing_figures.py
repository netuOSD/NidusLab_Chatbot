
from pathlib import Path
import json
import shutil

BASE_DIR = Path(__file__).resolve().parent.parent
EXTRACTED_DIR = BASE_DIR / "extracted"

JSON_FILE = EXTRACTED_DIR / "clean_figures.json"
PAGE_DIR = EXTRACTED_DIR / "page_previews"
OUTPUT_DIR = EXTRACTED_DIR / "missing_figure_pages"

missing_numbers = {1, 2, 3, 5, 10, 11, 12, 18}

with open(JSON_FILE, "r", encoding="utf-8") as file:
    figures = json.load(file)

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

for index, figure in enumerate(figures, start=1):
    if index not in missing_numbers:
        continue

    page_number = figure["page"]
    page_image = PAGE_DIR / f"page_{page_number}.png"

    if page_image.exists():
        output_file = OUTPUT_DIR / f"Figure_{index}_full_page.png"
        shutil.copy2(page_image, output_file)
        print(f"Saved Figure {index} - PDF Page {page_number}")
    else:
        print(f"Page image missing: {page_number}")

print("Finished saving missing figure pages.")
