
import json
from pathlib import Path
import chromadb
from sentence_transformers import SentenceTransformer

BASE_DIR = Path(__file__).resolve().parent.parent

input_path = BASE_DIR / "extracted" / "knowledge_chunks.json"
db_path = BASE_DIR / "chroma_db"

print("Loading knowledge chunks...")

with open(input_path, "r", encoding="utf-8") as f:
    chunks = json.load(f)

print("Loading embedding model...")

model = SentenceTransformer("all-MiniLM-L6-v2")

client = chromadb.PersistentClient(path=str(db_path))

collection = client.get_or_create_collection(
    name="niduslab_knowledge"
)

# Clear previous data if script is run again
existing = collection.count()

if existing > 0:
    client.delete_collection("niduslab_knowledge")
    collection = client.get_or_create_collection(
        name="niduslab_knowledge"
    )

print("Creating embeddings...")

for start in range(0, len(chunks), 16):
    batch = chunks[start:start + 16]

    documents = [item["content"] for item in batch]

    embeddings = model.encode(documents).tolist()

    ids = [
        f"chunk_{i}"
        for i in range(start, start + len(batch))
    ]

    metadatas = [
        {
            "section": item["section"],
            "page": item["page"],
            "type": item["type"],
            "label": item["label"]
        }
        for item in batch
    ]

    collection.add(
        ids=ids,
        documents=documents,
        embeddings=embeddings,
        metadatas=metadatas
    )

    print(f"Processed {min(start + 16, len(chunks))}/{len(chunks)}")

print("\nVector database created successfully!")
print("Total stored chunks:", collection.count())
print("Database location:", db_path)
