
# NidusLab PDF Chatbot

A PDF-based question-answering chatbot built with Python, FastAPI, ChromaDB, Sentence Transformers, and Google Gemini.

## Features

- Extracts text, tables, figures, and worked examples from a PDF textbook.
- Creates searchable knowledge chunks.
- Uses Sentence Transformers for embeddings.
- Stores embeddings in ChromaDB.
- Uses Gemini to generate answers from retrieved textbook context.
- Returns source information including page, type, and label.
- Shows calculations with working steps.
- Rejects questions outside the provided textbook.

## Technologies

- Python 3.12
- FastAPI
- Uvicorn
- PyMuPDF
- pdfplumber
- Sentence Transformers
- ChromaDB
- Google Gemini API

## Project Structure

```text
NidusLab_Chatbot/
├── data/
│   └── Machine_Learning_Essentials.pdf
├── extracted/
│   ├── pages.txt
│   ├── tables.json
│   ├── real_tables.json
│   ├── figure_data.json
│   ├── worked_examples.json
│   └── knowledge_chunks.json
├── src/
│   ├── app.py
│   ├── extract_pdf.py
│   ├── describe_figures.py
│   ├── build_knowledge.py
│   └── create_vector_db.py
├── tests/
│   ├── test_questions.md
│   └── TEST_REPORT.md
├── .env.example
├── .gitignore
├── README.md
├── ARCHITECTURE.md
└── AI_USAGE.md
```

## Setup

### 1. Clone the repository

```bash
git clone YOUR_PRIVATE_REPOSITORY_URL
cd NidusLab_Chatbot
```

### 2. Create virtual environment

```bash
py -3.12 -m venv .venv
```

### 3. Activate environment (Windows)

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install fastapi "uvicorn[standard]" pymupdf pdfplumber sentence-transformers chromadb google-genai python-dotenv pytest httpx pillow
```

### 5. Configure API key

Copy `.env.example` to `.env` and add your Gemini API key.

```text
GEMINI_API_KEY=your_api_key_here
```

### 6. Run the application

```bash
python src/create_vector_db.py
uvicorn src.app:app --reload
```

Open:

http://127.0.0.1:8000/docs

## API Usage

Endpoint:

`POST /ask`

Request:

```json
{
  "question": "What is machine learning?"
}
```

Response:

```json
{
  "answer": "Machine learning is...",
  "sources": [
    {
      "section": "PDF page 5",
      "page": 5,
      "type": "text",
      "label": ""
    }
  ]
}
```

## Design Decisions

- ChromaDB was selected for persistent vector storage.
- all-MiniLM-L6-v2 was selected as the embedding model.
- Gemini was used for answer generation.
- Retrieved textbook context is provided to the LLM to restrict answers to the book.
- Source metadata is stored with each chunk.
