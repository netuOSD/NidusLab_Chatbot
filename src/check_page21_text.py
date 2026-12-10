
from pathlib import Path

text = Path("extracted/pages.txt").read_text(encoding="utf-8")

keyword = "Interpreting a credit model"
position = text.find(keyword)

if position == -1:
    print("Worked Example not found in pages.txt")
else:
    print(text[max(0, position - 200):position + 1200])
