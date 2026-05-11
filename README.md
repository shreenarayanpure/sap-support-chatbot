# SAP Support Chatbot using RAG

## Project Overview

This project is an AI-powered SAP Support Chatbot developed using Retrieval-Augmented Generation (RAG).  
The chatbot helps SAP users troubleshoot SAP transaction and support issues using ingested SAP documentation and historical support datasets.

The system:
- Accepts SAP-related user queries
- Retrieves relevant SAP knowledge chunks
- Generates grounded responses
- Returns references and confidence scores

---

# Features

- SAP support query chatbot
- Excel dataset ingestion
- Semantic search using embeddings
- FAISS vector database
- Retrieval-Augmented Generation (RAG)
- Confidence score generation
- FastAPI backend APIs
- Streamlit frontend UI
- Swagger API testing

---

# Architecture

```text
User Query
    ↓
Streamlit Frontend / Swagger
    ↓
FastAPI Backend
    ↓
RAG Pipeline
    ↓
Sentence Embeddings
    ↓
FAISS Vector Search
    ↓
Retrieve Relevant SAP Chunks
    ↓
Generate AI Response
    ↓
Return Answer + References + Confidence
```

---

# Technologies Used

## Backend
- Python
- FastAPI
- Uvicorn

## AI / NLP
- Sentence Transformers
- HuggingFace Transformers
- FAISS
- RAG Architecture

## Frontend
- Streamlit

## Data Processing
- Pandas
- NumPy

---

# Installation Steps

## 1. Clone Repository

```bash
git clone YOUR_GITHUB_REPO_LINK
cd sap_chatbot
```

---

## 2. Create Virtual Environment

```bash
python -m venv venv
```

Activate environment:

### Windows

```bash
venv\Scripts\activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Run Data Ingestion

```bash
python backend/ingest.py
```

---

## 5. Run FastAPI Backend

```bash
uvicorn backend.app:app --reload
```

Swagger API:

```text
http://127.0.0.1:8000/docs
```

---

## 6. Run Streamlit Frontend

```bash
streamlit run frontend/streamlit_app.py
```

---

# API Endpoints

## GET /

Health check endpoint.

### Response

```json
{
  "message": "SAP Chatbot API Running"
}
```

---

## POST /chat

Ask SAP support question.

### Request

```json
{
  "question": "Why is F110 payment proposal not generating?"
}
```

### Response

```json
{
  "answer": "Possible causes include incorrect payment method setup and workflow configuration issues.",
  "references": [
    "SAP reference chunks"
  ],
  "confidence": 60.09
}
```

---

# Screenshots

## Swagger API

(Add Swagger screenshot here)

---

## Streamlit Frontend

(Add chatbot UI screenshot here)

---

## Project Folder Structure

(Add folder structure screenshot here)

---

# Future Improvements

- Use advanced LLMs (Mistral / Llama)
- Add conversational memory
- Deploy on cloud platforms
- Add authentication
- Improve SAP domain fine-tuning

---

# Author

Bhagyashri Narayanpure
