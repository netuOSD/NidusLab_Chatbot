
from pathlib import Path
from dotenv import load_dotenv
from google import genai
from PIL import Image
import os

BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env")

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

image_path = BASE_DIR / "extracted" / "page_previews" / "page_8.png"
image = Image.open(image_path)

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=[
        "Analyze this educational machine learning figure. "
        "Explain what the figure shows, its important components, "
        "and its meaning. Use only information visible in the image. "
        "Do not guess missing information.",
        image
    ]
)

print("Figure analysis successful!")
print(response.text)
