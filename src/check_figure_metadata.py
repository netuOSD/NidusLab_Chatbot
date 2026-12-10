
from pathlib import Path
import json

BASE_DIR = Path(__file__).resolve().parent.parent

CAPTION_PATH = BASE_DIR / "extracted" / "figure_captions.json"

with open(CAPTION_PATH, "r", encoding="utf-8") as file:
    figures = json.load(file)

print("Figure metadata report")
print("----------------------")

for figure in figures:
    print(
        f"Figure: {figure['figure_number']}"
        f" | Page: {figure['page']}"
        f" | Caption: {figure['caption']}"
    )

print("\nTotal figure records:", len(figures))
