# 🚀 Mini RAG Pipeline

A modular **Retrieval-Augmented Generation (RAG)** pipeline built with **FastAPI** and **LangChain**, demonstrating end-to-end LLM application architecture — from document ingestion to structured response generation.

---

## 📌 Overview

This project implements a lightweight yet complete **RAG system**, covering all essential components required to build real-world LLM-powered applications.

It allows users to upload documents (PDFs), process them into embeddings, store them in a vector database, and retrieve relevant context to generate accurate, structured responses.

---

## ⚙️ Features

* 📄 **Document Ingestion**

  * Upload and process PDF files
  * Automatic storage and preprocessing

* ✂️ **Text Chunking & Splitting**

  * Efficient document segmentation for better retrieval

* 🧠 **Embedding & Indexing**

  * Convert text into vector embeddings
  * Store in vector database (ChromaDB)

* 🔍 **Retrieval System**

  * Vector-based semantic search
  * Multi-query and contextual retrievers

* 🧩 **Prompt Engineering**

  * LangChain prompt templates
  * Dynamic context injection

* 📤 **Output Parsing**

  * Structured outputs
  * Clean and consistent responses

* ⚡ **FastAPI Backend**

  * Scalable API endpoints
  * Async file handling

---

## 🏗️ Project Structure

```
mini-rag-pipeline/
│
├── app/
│   ├── api/                # API routes
│   ├── core/               # Core configs
│   ├── generation/         # Answer generation logic
│   ├── indexing/           # Chunking, embeddings, ingestion
│   ├── retrieval/          # Retrieval strategies
│   └── main.py             # FastAPI entry point
│
├── data/                   # Uploaded PDFs + vector DB (ignored in git)
├── indexing_pipeline.py    # Indexing pipeline
├── rag_pipeline.py         # RAG pipeline
├── requirements.txt
└── README.md
```

---

## 🔄 Pipeline Flow

```
PDF Upload → Document Loader → Text Splitter → Embeddings → Vector Store
     ↓
User Query → Retriever → Prompt Template → LLM → Output Parser → Response
```

---

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/DanishIslam10/mini-rag-pipeline.git
cd mini-rag-pipeline
```

---

### 2. Create virtual environment

```bash
python -m venv venv
venv\Scripts\activate   # Windows
```

---

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Set environment variables

Create a `.env` file:

```env
OPENAI_API_KEY=your_api_key_here
```

---

### 5. Run the server

```bash
uvicorn app.main:app --reload
```

---

### 6. API Docs

Open:

```
http://127.0.0.1:8000/docs
```

---

## 📡 API Endpoints

### 📤 Upload Documents

```
POST /rag/upload
```

* Upload one or multiple PDF files
* Automatically triggers ingestion + indexing

---

### 💬 Query RAG Pipeline

```
POST /rag/query
```

* Ask questions based on uploaded documents
* Returns context-aware structured response

---

## 🧠 Tech Stack

* **FastAPI** – Backend framework
* **LangChain** – LLM orchestration
* **ChromaDB** – Vector database
* **Python** – Core language

---

## ⚠️ Notes

* The `data/` folder is ignored in Git (stores uploaded files & vector DB)
* Ensure PDFs contain extractable text (not scanned images)

---

## 🎯 Future Improvements

* Background ingestion (Celery / queues)
* Support for multiple file formats (DOCX, TXT)
* Cloud storage (AWS S3)
* Authentication & user-based document isolation

---

## 🤝 Contributing

Feel free to fork the repo and submit pull requests.

---

## 📬 Contact

**Danish Islam**
GitHub: https://github.com/DanishIslam10

---

## ⭐ Support

If you found this useful, give it a ⭐ on GitHub!
