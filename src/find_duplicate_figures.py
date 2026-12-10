
from pathlib import Path
import json

BASE_DIR = Path(__file__).resolve().parent.parent
FILE_PATH = BASE_DIR / "extracted" / "figure_captions.json"

with open(FILE_PATH, "r", encoding="utf-8") as file:
    figures = json.load(file)

for i, figure in enumerate(figures, start=1):
    print(
        f"{i}. {figure['figure_number']} "
        f"| Page {figure['page']}"
    )

print("\nTotal:", len(figures))
