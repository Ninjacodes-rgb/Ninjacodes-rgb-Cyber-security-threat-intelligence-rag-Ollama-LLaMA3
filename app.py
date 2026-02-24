import streamlit as st
from src.ingest import process_uploaded_pdfs
from src.rag_chain import create_rag_chain

st.set_page_config(
    page_title="Cyber Threat Intelligence RAG",
    page_icon="🔐",
    layout="wide"
)

st.title("🔐 Cyber Security Threat Intelligence Assistant (Ollama + LLaMA 3)")

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

uploaded_files = st.file_uploader(
    "Upload Cyber Security PDFs",
    type=["pdf"],
    accept_multiple_files=True
)

if uploaded_files:

    st.success(f"{len(uploaded_files)} file(s) uploaded successfully!")

    with st.spinner("Processing documents..."):
        chunks = process_uploaded_pdfs(uploaded_files)
        qa_chain = create_rag_chain(chunks)

    question = st.chat_input("Ask a question about the uploaded documents...")

    if question:

        st.session_state.chat_history.append(("user", question))

        with st.spinner("Analyzing threat intelligence..."):
            response = qa_chain.invoke(question)

        st.session_state.chat_history.append(("assistant", response))

        for role, message in st.session_state.chat_history:
            with st.chat_message(role):
                st.write(message)

else:
    st.info("Upload at least one PDF to begin.")