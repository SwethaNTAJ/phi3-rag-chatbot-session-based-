🚀 Project Overview

This project is a Retrieval-Augmented Generation (RAG) chatbot that allows users to upload PDF documents and ask intelligent questions based on the content.

It combines:

FastAPI backend for APIs
ChromaDB vector database for semantic search
HuggingFace embeddings for text representation
Phi-3 Mini (Ollama) as the local LLM for response generation
Streamlit UI for user interaction
Session-based memory system for multi-user chat history

The system retrieves relevant document chunks and uses an LLM to generate context-aware answers, making it useful for document Q&A, research assistants, and knowledge retrieval systems.

🧠 Architecture Diagram
🔷 System Flow
                    ┌──────────────────────┐
                    │      User UI         │
                    │     (Streamlit)      │
                    └─────────┬────────────┘
                              │
                              ▼
                    ┌──────────────────────┐
                    │     FastAPI Server   │
                    │  (Backend APIs)      │
                    └─────────┬────────────┘
                              │
        ┌─────────────────────┼─────────────────────┐
        │                     │                     │
        ▼                     ▼                     ▼
┌──────────────┐   ┌──────────────────┐   ┌─────────────────┐
│ PDF Loader   │   │ Embedding Model  │   │ Memory Module   │
│ (PyPDF)      │   │ (MiniLM)         │   │ (Session-based) │
└──────┬───────┘   └────────┬─────────┘   └────────┬────────┘
       │                    │                      │
       ▼                    ▼                      │
┌──────────────────────────────────────┐           │
│        ChromaDB Vector Store         │           │
│   (Stores document embeddings)       │           │
└──────────────────┬───────────────────┘           │
                   │                               │
                   ▼                               │
        ┌────────────────────────────┐             │
        │   Retriever (Top-K Docs)   │             │
        └────────────┬───────────────┘             │
                     ▼                             │
           ┌──────────────────────┐               │
           │  Phi-3 Mini (Ollama) │◄──────────────┘
           │  Response Generator   │
           └──────────────────────┘
                     │
                     ▼
           ┌──────────────────────┐
           │ Final Answer Output   │
           └──────────────────────┘
Explanation  

The system first converts uploaded PDFs into vector embeddings stored in ChromaDB.
When a user asks a question, relevant chunks are retrieved and passed to Phi-3 Mini along with chat history to generate context-aware responses.

  Tech Stack
🔹 Backend
FastAPI → API development
Uvicorn → ASGI server
🔹 AI / LLM Layer
Ollama → Local LLM runtime
Phi-3 Mini → Lightweight language model
Transformers → Model utilities
🔹 RAG Pipeline
LangChain → Orchestration framework
ChromaDB → Vector database
Sentence-Transformers → Embeddings (all-MiniLM-L6-v2)
🔹 Document Processing
PyPDF → PDF parsing
Python-Multipart → File upload handling
🔹 Frontend
Streamlit → Interactive UI
  API Endpoints
1.   Upload PDF
Endpoint:
POST /upload-pdf/
Description:

Uploads a PDF file, splits it into chunks, generates embeddings, and stores them in ChromaDB.

Request:
form-data:
file: PDF file
Response:
{
  "message": "PDF uploaded successfully"
}
2.   Ask Question
Endpoint:
GET /ask/
Parameters:
query (string) → user question
session_id (string, optional) → user session for memory
Example:
/ask/?query=What is machine learning?&session_id=user1
Response:
{
  "session_id": "user1",
  "query": "What is machine learning?",
  "answer": "Machine learning is ...",
  "sources": ["chunk1", "chunk2"],
  "chat_history": [...]
}
3.   Home
Endpoint:
GET /
Response:
{
  "message": "RAG API Running"
}
🎯 Key Features
📄 PDF-based knowledge assistant
🧠 Semantic search using embeddings
💬 Context-aware LLM responses (Phi-3 Mini)
🧾 Source chunk tracking
👥 Multi-user session memory
⚡ FastAPI backend with modular design
🎨 Streamlit UI for easy interaction


Conclusion:
“I built a project called a Session-Based RAG Chatbot using Phi-3 Mini. The goal of this system is to allow users to upload PDF documents and ask natural language questions based on the document content.

At a high level, this is a Retrieval-Augmented Generation system. When a user uploads a PDF, the document is first split into smaller chunks. These chunks are then converted into embeddings using a HuggingFace sentence transformer model. After that, the embeddings are stored in a ChromaDB vector database, which enables semantic search over the document.

When the user asks a question, the system performs a similarity search in ChromaDB to retrieve the most relevant chunks. These retrieved chunks are then passed as context to a local language model, Phi-3 Mini running via Ollama, which generates a final answer based on both the query and retrieved context.

One key enhancement I added is a session-based memory system, where each user has a separate chat history. This allows the chatbot to maintain context across multiple questions within the same session, making the conversation more natural and intelligent.

The backend is built using FastAPI, which exposes endpoints for PDF upload and question answering. For the frontend, I used Streamlit to create a simple interactive interface where users can upload documents and chat with the system.

From a design perspective, the system is modular—separating document processing, embedding generation, retrieval, and response generation. This makes it easy to scale or replace components like the LLM or vector database in the future.

Overall, this project helped me understand real-world RAG pipelines, vector databases, and how to integrate local LLMs into production-style applications without relying on external APIs.”