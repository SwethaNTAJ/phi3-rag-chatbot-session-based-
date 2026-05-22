 

from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

DB_PATH = "chroma_db"

embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

def retrieve_docs(query, k=5, score_threshold=0.3):

    vector_store = Chroma(
        persist_directory=DB_PATH,
        embedding_function=embedding_model
    )

    print("\n========== CHROMA DB INFO ==========")
    print("Total vectors in DB:", vector_store._collection.count())
    print("====================================\n")

    #   IMPORTANT: use similarity_search_with_score
    results = vector_store.similarity_search_with_score(query, k=k)

    filtered_docs = []

    for doc, score in results:
        print(f"\n[DEBUG] score: {score}")
        print(doc.page_content[:200])

        #   lower score = better (for cosine distance in Chroma)
        if score < score_threshold:
            filtered_docs.append(doc)

    return filtered_docs