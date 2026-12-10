
from pathlib import Path
import pymupdf
import json

BASE_DIR = Path(__file__).resolve().parent.parent

PDF_PATH = BASE_DIR / "data" / "Machine_Learning_Essentials.pdf"
FIGURE_FILE = BASE_DIR / "extracted" / "clean_figures.json"

OUTPUT_DIR = BASE_DIR / "extracted" / "figure_images"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

with open(FIGURE_FILE, "r", encoding="utf-8") as file:
    figures = json.load(file)

pdf = pymupdf.open(PDF_PATH)

for index, figure in enumerate(figures, start=1):

    page_number = figure["page"]
    page = pdf[page_number - 1]

    figure_number = figure["figure_number"].rstrip(".")

    # Search for the caption on the page
    matches = page.search_for(figure_number)

    if not matches:
        print(f"Caption not found: {figure_number}")
        continue

    caption_rect = matches[0]

    # Crop the page area above the caption
    crop_rect = pymupdf.Rect(
        0,
        max(0, caption_rect.y0 - 260),
        page.rect.width,
        caption_rect.y1
    )

    pix = page.get_pixmap(
        matrix=pymupdf.Matrix(2, 2),
        clip=crop_rect,
        alpha=False
    )

    safe_name = figure_number.replace(" ", "_")

    output_path = OUTPUT_DIR / f"{safe_name}.png"

    pix.save(output_path)

    print(f"Saved: {safe_name}.png")

pdf.close()

print("\nFigure image extraction completed.")
print(f"Output folder: {OUTPUT_DIR}")
