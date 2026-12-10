
# System Architecture

## 1. PDF Processing

The Machine Learning Essentials textbook is processed using PyMuPDF and pdfplumber.

The extraction pipeline collects:
- Text from PDF pages
- Tables with page information
- Figure captions and figure descriptions
- Worked examples

Figure descriptions are generated using Gemini vision capabilities and full-page previews.

## 2. Chunking Strategy

The extracted information is stored in separate knowledge chunks.

- Text is divided into smaller chunks of approximately 1500 characters.
- Tables are kept together as individual chunks.
- Figures are stored with their captions and descriptions.
- Worked examples are stored as formula-related chunks.

This approach helps preserve the meaning of structured content.

## 3. Embedding and Vector Storage

The all-MiniLM-L6-v2 Sentence Transformer model converts each chunk into an embedding.

ChromaDB stores:
- Chunk content
- Embedding vectors
- Section
- Page
- Content type
- Label

A total of 82 chunks were stored in the vector database.

## 4. Query Processing

1. The user submits a question to the FastAPI `/ask` endpoint.
2. The question is converted into an embedding.
3. ChromaDB retrieves the five nearest chunks.
4. Retrieved content and metadata are added to the prompt.
5. Gemini generates an answer using the supplied textbook context.
6. The API returns the answer and source information.

## 5. Out-of-book Handling

The prompt instructs Gemini to respond with:

"I don't know. This information is not available in the provided book."

If the generated answer starts with this response, the API returns an empty source list.

## 6. Error Handling

- Empty questions return HTTP 400.
- Invalid request structures are validated by Pydantic.
- Unexpected chatbot errors return HTTP 500.
