
from pathlib import Path
import pymupdf
import json

BASE_DIR = Path(__file__).resolve().parent.parent

PDF_PATH = BASE_DIR / "data" / "Machine_Learning_Essentials.pdf"

CAPTION_PATH = BASE_DIR / "extracted" / "figure_captions.json"

OUTPUT_DIR = BASE_DIR / "extracted" / "figure_pages"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

with open(CAPTION_PATH, "r", encoding="utf-8") as file:
    figures = json.load(file)

pdf = pymupdf.open(PDF_PATH)

saved_pages = set()

for figure in figures:

    page_number = figure["page"]

    if page_number in saved_pages:
        continue

    page = pdf[page_number - 1]

    pix = page.get_pixmap(
        matrix=pymupdf.Matrix(2, 2),
        alpha=False
    )

    output_path = OUTPUT_DIR / f"page_{page_number}.png"

    pix.save(output_path)

    saved_pages.add(page_number)

    print(f"Saved figure page: {page_number}")

pdf.close()

print("\nFigure page extraction completed.")
print(f"Total unique pages: {len(saved_pages)}")
