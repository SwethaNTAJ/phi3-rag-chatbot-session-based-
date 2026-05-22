from langchain_community.vectorstores import Chroma
# from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_huggingface import HuggingFaceEmbeddings
import os

embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

 
 
DB_PATH = "chroma_db"

def create_vector_store(chunks):
    print(f"\nTotal chunks received: {len(chunks)}")

    #   STEP 1: CLEAR OLD DB (IMPORTANT FIX)
    if os.path.exists(DB_PATH):
        print("Deleting old vector DB...")
        import shutil
        shutil.rmtree(DB_PATH)

    #   STEP 2: CREATE FRESH VECTOR STORE
    vector_store = Chroma.from_documents(
        documents=chunks,
        embedding=embedding_model,
        persist_directory=DB_PATH,
        collection_name="rag_collection"
    )
    

    print(f"Total stored vectors: {vector_store._collection.count()}")

    return vector_store