# app.py

import os
from dotenv import load_dotenv
import streamlit as st
from langchain_community.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import FAISS
from langchain.chains import RetrievalQA

# --- Load API keys ---
load_dotenv()

# --- Streamlit UI setup ---
st.set_page_config(page_title="📘 PDF Search Assistant", layout="wide")
st.title("📘 AI-Powered PDF Search Assistant")
st.write("Upload a PDF and ask questions about its content.")

# File uploader
uploaded_file = st.file_uploader("Upload a PDF", type="pdf")

if uploaded_file is not None:
    # Save uploaded file temporarily
    with open("uploaded.pdf", "wb") as f:
        f.write(uploaded_file.read())

    # Step 1: Load PDF
    loader = PyPDFLoader("uploaded.pdf")
    documents = loader.load()
    # st.success(f"✅ Loaded {len(documents)} pages from PDF.")

    # Step 2: Split text into chunks
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    docs = text_splitter.split_documents(documents)
    # st.success(f"✅ Split into {len(docs)} chunks.")

    # Step 3: Store in FAISS
    embeddings = OpenAIEmbeddings(openai_api_key=os.getenv("OPENAI_API_KEY"))
    vectorstore = FAISS.from_documents(docs, embeddings)
    # st.success("✅ Embeddings created & stored in FAISS.")

    # Step 4: Create QA chain
    llm = ChatOpenAI(model="gpt-4o-mini", openai_api_key=os.getenv("OPENAI_API_KEY"))
    retriever = vectorstore.as_retriever(search_kwargs={"k": 3})
    qa_chain = RetrievalQA.from_chain_type(
        llm=llm, retriever=retriever, chain_type="stuff"
    )

    # Step 5: User question input
    query = st.text_input("Ask a question about the PDF:")

    if query:
        with st.spinner("🤔 Thinking..."):
            answer = qa_chain.run(query)

        st.subheader("🤖 Answer:")
        st.write(answer)
