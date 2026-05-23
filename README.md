Section 1: Context (Brief)
Project Title

RAG-based PDF Question Answering Assistant using FastAPI, ChromaDB, Ollama and Phi-3 Mini

One Paragraph Description

I developed an end-to-end Retrieval-Augmented Generation (RAG) application that allows users to upload PDF documents and ask natural language questions about their content. The system extracts text from PDFs, splits the content into semantic chunks, generates embeddings using Sentence Transformers, stores them in ChromaDB, retrieves relevant chunks using vector similarity search, and generates answers using the Phi-3 Mini LLM running locally through Ollama. The application supports multi-user chat sessions through session-based memory and provides an interactive interface using Streamlit.

Primary Technical Constraints
Limited hardware resources since the application runs locally.
Small open-source LLMs such as TinyLlama produced hallucinations and inaccurate responses.
Need for low-latency retrieval and answer generation.
Maintaining conversation context across multiple user sessions.
Ensuring answers are grounded in uploaded documents rather than model knowledge.
Section 2: Technical Implementation
Architecture Diagram
                User
                  |
                  v
          Streamlit Frontend
                  |
                  v
             FastAPI API
                  |
       ---------------------
       |                   |
       v                   v

 PDF Upload          Ask Question
       |                   |
       v                   |
 PDF Loader               |
       |                   |
       v                   |
 Text Splitter            |
       |                   |
       v                   |
 Embeddings Model         |
(all-MiniLM-L6-v2)        |
       |                   |
       v                   |
    ChromaDB <-------------
       |
       v
 Similarity Search
       |
       v
 Retrieved Chunks
       |
       v
 Phi-3 Mini (Ollama)
       |
       v
 Generated Answer
       |
       v
  Session Memory
       |
       v
    Response
2-Sentence Explanation

The system follows a Retrieval-Augmented Generation architecture where document content is first converted into vector embeddings and stored inside ChromaDB. When a user asks a question, relevant chunks are retrieved from the vector database and provided as context to Phi-3 Mini, which generates a grounded answer.

Code Walkthrough of One Critical Function
retrieve_docs()
def retrieve_docs(query):

    vector_store = Chroma(
        persist_directory=DB_PATH,
        embedding_function=embedding_model
    )

    retriever = vector_store.as_retriever(
        search_kwargs={"k": 5}
    )

    results = retriever.invoke(query)

    return results
Explanation

This function performs semantic retrieval.

Step 1:
Loads the ChromaDB vector store.

Step 2:
Converts the query into embeddings using the same embedding model.

Step 3:
Performs vector similarity search.

Step 4:
Returns the top 5 most relevant chunks.

These chunks are later provided to the LLM as context.

Data Flow for One Key Operation
User asks a question
User Question
      |
      v
FastAPI Endpoint
      |
      v
Retrieve Top-K Chunks
      |
      v
Build Context
      |
      v
Load Previous Chat Memory
      |
      v
Create Prompt
      |
      v
Phi-3 Mini (Ollama)
      |
      v
Generate Answer
      |
      v
Store in Memory
      |
      v
Return Answer + Sources
Section 3: Technical Decisions (Core)
Decision 1: ChromaDB instead of FAISS
Why?

ChromaDB provides persistent storage and metadata support out of the box.

Trade-off

Pros:

Easy setup
Persistent storage
LangChain integration

Cons:

Slower than FAISS for very large datasets
Interview Answer

"I selected ChromaDB because it provides persistence and easy integration with LangChain. Although FAISS offers faster retrieval for very large datasets, ChromaDB was more suitable for rapid development and local deployment."

Decision 2: Phi-3 Mini instead of TinyLlama
Why?

TinyLlama produced incomplete and hallucinated answers.

Phi-3 Mini provided:

Better reasoning
Better instruction following
Higher answer quality
Trade-off

Pros:

Better accuracy
Better context understanding

Cons:

Slightly higher inference time
More RAM usage
Interview Answer

"Initially I used TinyLlama, but answer quality was inconsistent. After testing multiple local models, Phi-3 Mini produced significantly better grounded responses, so I migrated to Phi-3 Mini despite the small increase in resource usage."

Scaling Bottleneck
Problem

Every user query performs:

Load Chroma
Retrieve Documents
Call LLM
Generate Answer

As documents grow, retrieval latency increases.

Mitigation Strategy
Current

Top-K retrieval:

search_kwargs={"k":5}

reduces unnecessary context.

Future Improvements
Redis caching
Hybrid search
Rerankers
Async processing
Distributed vector database
Interview Answer

"The primary bottleneck is retrieval and LLM inference latency as the document corpus grows. To address this, I limited retrieval to Top-K chunks and would further improve scalability using caching, reranking, and distributed vector storage."

Section 4: Learning & Iteration
One Technical Mistake
Mistake

Initially I used TinyLlama expecting acceptable answer quality.

Problem

The model often hallucinated and generated incomplete responses.

What I Learned

Model selection is extremely important in RAG systems. Even with good retrieval, weak LLMs can significantly reduce answer quality.

Interview Answer

"My biggest learning was realizing that retrieval quality alone is not enough. The language model must also be capable of understanding and synthesizing retrieved context effectively."