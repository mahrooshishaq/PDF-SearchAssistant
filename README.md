# 📘 AI-Powered PDF Search Assistant

An AI-powered assistant that lets you **upload a PDF, ask questions in plain English, and get accurate answers** based on the document content.  
This project uses **LangChain**, **FAISS**, and **OpenAI** to implement a **Retrieval-Augmented Generation (RAG) pipeline**.

---

## 🚀 Features

- Upload any PDF and interact with it
- Embeddings stored in **FAISS** vector database
- Uses **OpenAI LLM** for context-based answers
- Clean **Streamlit web interface**
- Secure API key handling with `.env`

---

## 🔄 Project Flow

Here's how the assistant works internally:

1. **Upload PDF** → You provide a PDF file (a sample PDF is already included in this repo: `sample.pdf`)
2. **Text Extraction** → The app extracts text from all pages
3. **Chunking** → The text is split into smaller chunks for efficient retrieval
4. **Embeddings** → Each chunk is converted into a numerical vector (embedding) using OpenAI
5. **Vector Store (FAISS)** → All embeddings are stored in FAISS for fast similarity search
6. **User Question** → You type a question in plain English
7. **Retriever** → FAISS finds the most relevant chunks from the PDF
8. **LLM (OpenAI)** → The assistant uses these chunks to generate an accurate, context-aware answer
9. **Answer** → Displayed in a clean interface, grounded in the PDF's content

---

## 🛠️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/pdf-search-assistant.git
cd pdf-search-assistant
```

### 2. Create a virtual environment

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set up API key

Create a `.env` file in the root folder and add:

```ini
OPENAI_API_KEY=your_api_key_here
```

### 5. Run the application

```bash
streamlit run app.py
```

The app will open at: http://localhost:8501

---

## 📄 Sample PDF Included

This repo includes a sample PDF (`sample.pdf`).  
You can upload this file in the app and try asking questions such as:

- "Which tools are required to compile a .tex file into a .pdf file?"
- "What is the purpose of ghostscript according to this document?"
- "How should I include chapters in my main LaTeX document?"

---

## 🖼️ Screenshots

### Uploading a PDF
![Screenshot 1](Screenshot1.png)

### Asking a Question
![Screenshot 2](Screenshot2.png)