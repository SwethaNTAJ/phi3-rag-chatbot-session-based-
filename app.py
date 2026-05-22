 

from fastapi import FastAPI, UploadFile, File
import shutil
import os

from utils.memory import add_to_memory, format_memory, get_history
from utils.pdf_loader import load_and_split_pdf
from utils.embeddings import create_vector_store
from utils.retriever import retrieve_docs
from utils.llm import generate_answer

app = FastAPI()

# ensure data folder exists
os.makedirs("data", exist_ok=True)


# ----------------------------
# Upload PDF API
# ----------------------------
@app.post("/upload-pdf/")
async def upload_pdf(file: UploadFile = File(...)):

    file_path = f"data/{file.filename}"

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # 1. Load + split PDF
    chunks = load_and_split_pdf(file_path)

    # 2. Create embeddings + store in ChromaDB
    create_vector_store(chunks)

    return {
        "message": "PDF uploaded successfully",
        "total_chunks": len(chunks)
    }


# ----------------------------
# Ask Question API (RAG + Memory)
# ----------------------------
@app.get("/ask/")
def ask_question(query: str, session_id: str = "default"):

    # 1. Retrieve relevant chunks
    docs = retrieve_docs(query)

    # 2. Build context
    context = "\n".join([doc.page_content for doc in docs])

    # 3. Get session-based memory
    history_text = format_memory(session_id)

    # 4. Generate answer using LLM
    answer = generate_answer(
        query,
        context,
        history_text
    )

    # 5. Save to memory
    add_to_memory(session_id, query, answer)

    # 6. Return structured response
    return {
        "session_id": session_id,
        "query": query,
        "answer": answer,
        "sources": [doc.page_content for doc in docs],
        "chat_history": get_history(session_id)
    }


# ----------------------------
# Health Check
# ----------------------------
@app.get("/")
def home():
    return {
        "message": "RAG API Running 🚀",
        "status": "healthy"
    }