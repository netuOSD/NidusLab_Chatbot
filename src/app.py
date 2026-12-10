
import os
from pathlib import Path

import chromadb
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from dotenv import load_dotenv
from sentence_transformers import SentenceTransformer
from google import genai

# Project folder
BASE_DIR = Path(__file__).resolve().parent.parent

# Load API key
load_dotenv(BASE_DIR / ".env")
API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise RuntimeError("GEMINI_API_KEY is missing from .env")

# Create FastAPI app
app = FastAPI(title="NidusLab PDF Chatbot")

# Load embedding model
embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

# Connect to ChromaDB
chroma_client = chromadb.PersistentClient(
    path=str(BASE_DIR / "chroma_db")
)

collection = chroma_client.get_collection(
    name="niduslab_knowledge"
)

# Connect Gemini
gemini_client = genai.Client(api_key=API_KEY)


class QuestionRequest(BaseModel):
    question: str


@app.get("/")
def home():
    return {
        "message": "NidusLab PDF Chatbot is running!"
    }


@app.post("/ask")
def ask_question(request: QuestionRequest):

    question = request.question.strip()

    # Check empty question
    if not question:
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty."
        )

    try:
        # Convert question into embedding
        question_embedding = embedding_model.encode(
            [question]
        ).tolist()

        # Retrieve relevant chunks
        results = collection.query(
            query_embeddings=question_embedding,
            n_results=5
        )

        documents = results["documents"][0]
        metadatas = results["metadatas"][0]

        if not documents:
            return {
                "answer": "I don't know. This information is not available in the provided book.",
                "sources": []
            }

        # Prepare context
        context_parts = []

        for document, metadata in zip(documents, metadatas):
            context_parts.append(
                f"Section: {metadata['section']}\n"
                f"Page: {metadata['page']}\n"
                f"Type: {metadata['type']}\n"
                f"Label: {metadata['label']}\n"
                f"Content: {document}"
            )

        context = "\n\n".join(context_parts)

        # Prepare prompt
        prompt = f"""
You are a chatbot that answers questions using ONLY
the provided Machine Learning Essentials textbook context.

Rules:
1. Answer only using the supplied context.
2. If the answer is not available in the context,
   say exactly:
   I don't know. This information is not available in the provided book.
3. Never invent facts or sources.
4. Correct false assumptions using the book.
5. For calculations, show the formula and working.
6. Keep the answer clear and concise.

BOOK CONTEXT:
{context}

QUESTION:
{question}
"""

        # Generate answer
        response = gemini_client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        answer = response.text or (
            "I don't know. This information is not available "
            "in the provided book."
        )

        # Return empty sources for out-of-book answers
        if answer.strip().lower().startswith("i don't know"):
            return {
                "answer": answer,
                "sources": []
            }

        # Prepare source list
        sources = []

        for metadata in metadatas:
            source = {
                "section": metadata["section"],
                "page": metadata["page"],
                "type": metadata["type"],
                "label": metadata["label"]
            }

            if source not in sources:
                sources.append(source)

        return {
            "answer": answer,
            "sources": sources
        }

    except HTTPException:
        raise

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Chatbot error: {str(error)}"
        )
