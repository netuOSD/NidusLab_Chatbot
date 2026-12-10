
# AI Usage Disclosure

## AI Tools Used

- ChatGPT: Used for coding guidance, debugging, documentation, and project planning.
- Google Gemini: Used for figure description generation and chatbot answer generation.

## AI-Assisted Work

ChatGPT assisted with:
- Python code structure
- PDF extraction scripts
- Chunking and vector database implementation
- FastAPI endpoint implementation
- Debugging and documentation

Gemini assisted with:
- Describing textbook figures
- Generating answers from retrieved textbook content

## My Contributions

I created the project structure, installed dependencies, configured the environment and API key, executed the scripts, inspected extracted data, tested the API, and reviewed the generated results.

## One AI Suggestion I Declined

An early extraction approach treated every detected PDF drawing as a separate figure. I did not use that approach because many drawings were only parts of diagrams or decorative elements.

## One AI Mistake I Found

An early table extraction attempt returned false tables from figure content and chapter summaries. I checked the extracted records against the PDF and created a separate extraction process for the 15 actual tables.
