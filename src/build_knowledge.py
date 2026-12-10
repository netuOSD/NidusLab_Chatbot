
import json
import re
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
EXTRACTED = BASE_DIR / "extracted"

chunks = []


def add_chunk(section, page, item_type, label, content):
    if content and str(content).strip():
        chunks.append({
            "section": section,
            "page": page,
            "type": item_type,
            "label": label,
            "content": str(content).strip()
        })


# 1. Extracted PDF text
text = (EXTRACTED / "pages.txt").read_text(encoding="utf-8")

pages = re.split(r"===== PDF PAGE (\d+) =====", text)

for i in range(1, len(pages), 2):
    page_number = int(pages[i])
    page_text = pages[i + 1].strip()

    # Split text at paragraph boundaries.
    paragraphs = [
        p.strip() for p in re.split(r"\n\s*\n", page_text)
        if p.strip()
    ]

    current = ""

    for paragraph in paragraphs:
        if len(current) + len(paragraph) <= 1500:
            current += "\n" + paragraph
        else:
            if current.strip():
                add_chunk(
                    f"PDF page {page_number}",
                    page_number,
                    "text",
                    "",
                    current
                )
            current = paragraph

    if current.strip():
        add_chunk(
            f"PDF page {page_number}",
            page_number,
            "text",
            "",
            current
        )


# 2. Extracted tables
with open(EXTRACTED / "real_tables.json", encoding="utf-8") as f:
    tables = json.load(f)

for table in tables:
    add_chunk(
        f"PDF page {table['page']}",
        table["page"],
        "table",
        table["label"],
        table["content"]
    )


# 3. Figure descriptions
with open(EXTRACTED / "figure_data.json", encoding="utf-8") as f:
    figures = json.load(f)

for figure in figures:
    content = (
        figure.get("caption", "")
        + "\n\n"
        + figure.get("description", "")
    )

    add_chunk(
        f"PDF page {figure['page']}",
        figure["page"],
        "figure",
        figure["figure_number"],
        content
    )


# 4. Worked examples
with open(EXTRACTED / "worked_examples.json", encoding="utf-8") as f:
    examples = json.load(f)

for example in examples:
    add_chunk(
        example["section"],
        example["page"],
        "formula",
        example["title"],
        example["content"]
    )


# Save complete knowledge base
output_path = EXTRACTED / "knowledge_chunks.json"

with open(output_path, "w", encoding="utf-8") as f:
    json.dump(chunks, f, ensure_ascii=False, indent=2)


# Show summary
from collections import Counter

counts = Counter(chunk["type"] for chunk in chunks)

print("Knowledge base created successfully!")
print("Total chunks:", len(chunks))

for item_type, count in counts.items():
    print(item_type, ":", count)

print("Saved:", output_path)
