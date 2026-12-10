
from pathlib import Path
import pymupdf

BASE_DIR = Path(__file__).resolve().parent.parent
PDF_PATH = BASE_DIR / "data" / "Machine_Learning_Essentials.pdf"

OUTPUT_DIR = BASE_DIR / "extracted" / "page_previews"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

pdf = pymupdf.open(PDF_PATH)

for page_number, page in enumerate(pdf, start=1):
    pix = page.get_pixmap(matrix=pymupdf.Matrix(1.5, 1.5))
    
    output_path = OUTPUT_DIR / f"page_{page_number}.png"
    pix.save(output_path)

print(f"Total pages: {len(pdf)}")
print("Page previews created successfully.")
print(f"Saved in: {OUTPUT_DIR}")

pdf.close()
