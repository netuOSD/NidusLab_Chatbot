
from pathlib import Path
from PIL import Image, ImageDraw

BASE_DIR = Path(__file__).resolve().parent.parent

FIGURE_DIR = BASE_DIR / "extracted" / "figure_images"
OUTPUT_FILE = BASE_DIR / "extracted" / "figure_contact_sheet.png"

files = sorted(FIGURE_DIR.glob("*.png"))

thumb_width = 300
thumb_height = 220
label_height = 35
columns = 3
rows = (len(files) + columns - 1) // columns

sheet = Image.new(
    "RGB",
    (columns * thumb_width, rows * (thumb_height + label_height)),
    "white"
)

draw = ImageDraw.Draw(sheet)

for index, file_path in enumerate(files):

    image = Image.open(file_path).convert("RGB")
    image.thumbnail((thumb_width - 20, thumb_height - 20))

    x = (index % columns) * thumb_width
    y = (index // columns) * (thumb_height + label_height)

    sheet.paste(image, (x + 10, y + 10))

    draw.text(
        (x + 10, y + thumb_height),
        file_path.stem,
        fill="black"
    )

sheet.save(OUTPUT_FILE)

print("Contact sheet created.")
print("Total figures:", len(files))
print("Saved:", OUTPUT_FILE)
