
from pathlib import Path
from dotenv import load_dotenv
from google import genai
from PIL import Image
import json
import os

BASE_DIR = Path(__file__).resolve().parent.parent
EXTRACTED_DIR = BASE_DIR / "extracted"

load_dotenv(BASE_DIR / ".env")

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

DATA_FILE = EXTRACTED_DIR / "figure_data.json"
OUTPUT_FILE = EXTRACTED_DIR / "figure_data.json"
PAGE_DIR = EXTRACTED_DIR / "page_previews"

with open(DATA_FILE, "r", encoding="utf-8") as file:
    figures = json.load(file)

for index, figure in enumerate(figures, start=1):

    print(f"\nAnalyzing figure {index}/{len(figures)}")

    page_number = figure["page"]
    figure_number = figure["figure_number"]

    image_path = PAGE_DIR / f"page_{page_number}.png"

    if not image_path.exists():
        print("Page image not found. Skipping.")
        continue

    try:
        image = Image.open(image_path)

        prompt = f"""
        Analyze the textbook figure numbered {figure_number}.

        The image contains a full textbook page.
        Find and analyze ONLY the requested figure.
        Ignore unrelated paragraphs and other page content.

        Explain:
        1. What the figure shows.
        2. Its important visual components and labels.
        3. How the diagram, chart, or illustration works.
        4. What the figure means in the context of machine learning.

        Use only information visible in the image.
        Do not invent missing labels or details.
        If the requested figure is not visible, clearly say NOT_VISIBLE.

        Write a clear and detailed description for a PDF chatbot.
        """

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=[prompt, image]
        )

        description = response.text or ""

        figure["description"] = description
        figure["image_path"] = str(image_path)
        figure["analysis_status"] = (
            "success" if "NOT_VISIBLE" not in description
            else "not_visible"
        )

        with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
            json.dump(figures, file, indent=4, ensure_ascii=False)

        print(f"Completed: {figure_number}")

    except Exception as error:
        print(f"Error analyzing {figure_number}: {error}")
        print("Progress saved. You can run this script again.")

        break

print("\nFigure analysis process finished.")
