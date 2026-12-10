
from pathlib import Path
import pymupdf

BASE_DIR = Path(__file__).resolve().parent.parent
PDF_PATH = BASE_DIR / "data" / "Machine_Learning_Essentials.pdf"

pdf = pymupdf.open(PDF_PATH)

total_drawings = 0

for page_number, page in enumerate(pdf, start=1):
    drawings = page.get_drawings()

    if drawings:
        print(
            f"Page {page_number}: "
            f"{len(drawings)} drawings found"
        )

    total_drawings += len(drawings)

print("\nDrawing check completed.")
print(f"Total drawings: {total_drawings}")

pdf.close()
