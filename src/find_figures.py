
from pathlib import Path
import pymupdf
import re
import json

BASE_DIR = Path(__file__).resolve().parent.parent
PDF_PATH = BASE_DIR / "data" / "Machine_Learning_Essentials.pdf"

OUTPUT_DIR = BASE_DIR / "extracted"
OUTPUT_DIR.mkdir(exist_ok=True)

pdf = pymupdf.open(PDF_PATH)

figure_results = []

for page_number, page in enumerate(pdf, start=1):

    lines = page.get_text("text").splitlines()

    for line_number, line in enumerate(lines):

        match = re.match(
            r"^\s*(Figure\s+\d+(?:\.\d+)*\.)\s*(.*)$",            line.strip(),
            re.IGNORECASE
        )

        if match:

            figure_number = match.group(1).strip()
            caption_text = match.group(2).strip()

            if line_number + 1 < len(lines):
                next_line = lines[line_number + 1].strip()

                if next_line:
                    caption_text += " " + next_line

            figure_results.append({
                "page": page_number,
                "figure_number": figure_number,
                "caption": caption_text
            })

output_path = OUTPUT_DIR / "figure_captions.json"

output_path.write_text(
    json.dumps(figure_results, indent=2, ensure_ascii=False),
    encoding="utf-8"
)

print("Figure caption filtering completed.")
print(f"Total captions found: {len(figure_results)}")

for item in figure_results:
    print(
        f"Page {item['page']}: "
        f"{item['figure_number']} - {item['caption']}"
    )

pdf.close()
