from pathlib import Path
import fitz
import pdfplumber
import json

# Project folder
BASE_DIR = Path(__file__).resolve().parent.parent

# Input PDF
PDF_PATH = BASE_DIR / "data" / "Machine_Learning_Essentials.pdf"

# Output folder
OUTPUT_DIR = BASE_DIR / "extracted"
OUTPUT_DIR.mkdir(exist_ok=True)

# Extract text from every page
pdf = fitz.open(PDF_PATH)

all_text = []

for page_number, page in enumerate(pdf, start=1):
    text = page.get_text("text")

    all_text.append(
        f"\n\n===== PDF PAGE {page_number} =====\n\n{text}"
    )

text_output = OUTPUT_DIR / "pages.txt"
text_output.write_text("\n".join(all_text), encoding="utf-8")

print(f"Total pages: {len(pdf)}")
print("Text extraction completed.")

pdf.close()

# Extract tables from every page
all_tables = []

with pdfplumber.open(PDF_PATH) as pdf:
    for page_number, page in enumerate(pdf.pages, start=1):
        tables = page.extract_tables()

        for table_number, table in enumerate(tables, start=1):
            all_tables.append({
                "page": page_number,
                "table_number": table_number,
                "data": table
            })

table_output = OUTPUT_DIR / "tables.json"
table_output.write_text(
    json.dumps(all_tables, ensure_ascii=False, indent=2),
    encoding="utf-8"
)

print(f"Total tables extracted: {len(all_tables)}")
print("Table extraction completed.")
print("Check the extracted folder.")
