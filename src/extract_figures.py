from pathlib import Path
import fitz

BASE_DIR = Path(__file__).resolve().parent.parent

PDF_PATH = BASE_DIR / "data" / "Machine_Learning_Essentials.pdf"

FIGURE_DIR = BASE_DIR / "extracted" / "figures"
FIGURE_DIR.mkdir(parents=True, exist_ok=True)

pdf = fitz.open(PDF_PATH)

total_images = 0

for page_number, page in enumerate(pdf, start=1):

    images = page.get_images(full=True)

    for image_number, image_info in enumerate(images, start=1):

        xref = image_info[0]

        image_data = pdf.extract_image(xref)

        image_bytes = image_data["image"]
        image_extension = image_data["ext"]

        image_name = (
            f"page_{page_number}_image_{image_number}."
            f"{image_extension}"
        )

        image_path = FIGURE_DIR / image_name

        image_path.write_bytes(image_bytes)

        total_images += 1

        print(f"Saved: {image_name}")

pdf.close()

print("\nImage extraction completed.")
print(f"Total images extracted: {total_images}")
print(f"Images saved in: {FIGURE_DIR}")
