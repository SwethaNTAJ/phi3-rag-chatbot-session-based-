import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

st.title("Multi-User Session-Based RAG Chatbot using Local LLM (Phi-3)")

# Session ID input
session_id = st.text_input("Session ID", value="user1")

# ---------------------------
# PDF UPLOAD SECTION
# ---------------------------
st.header("  Upload PDF")

uploaded_file = st.file_uploader("Upload your PDF", type=["pdf"])

if uploaded_file is not None:
    files = {"file": uploaded_file.getvalue()}

    if st.button("Upload"):
        res = requests.post(f"{API_URL}/upload-pdf/", files={"file": uploaded_file})
        st.write(res.json())

# ---------------------------
# ASK QUESTION SECTION
# ---------------------------
st.header("  Ask Question")

query = st.text_input("Enter your question")

if st.button("Ask"):
    if query:

        response = requests.get(
            f"{API_URL}/ask/",
            params={
                "query": query,
                "session_id": session_id
            }
        )

        data = response.json()

        st.subheader("  Answer")
        st.write(data["answer"])

        st.subheader("  Sources")
        for i, src in enumerate(data["sources"]):
            st.text(f"Chunk {i+1}")
            st.write(src)

        st.subheader("  Chat History")
        st.json(data["chat_history"])