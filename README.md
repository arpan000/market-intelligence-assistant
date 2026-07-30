# 📊 Market Intelligence Assistant using Hybrid Retrieval-Augmented Generation (RAG)

An AI-powered Market Intelligence Assistant that enables users to upload company reports, annual reports, industry reports, and research papers, then ask natural language business questions to obtain context-aware insights. The system combines **Retrieval-Augmented Generation (RAG)**, **Large Language Models (LLMs)**, **semantic search**, and **real-time market news retrieval** to support faster business research and decision-making.

---

## 🚀 Project Overview

Business analysts, investors, and researchers often spend hours reading lengthy annual reports and market research documents to extract useful information.

This project automates that process by allowing users to upload documents and ask questions in natural language. Instead of generating answers from general knowledge, the assistant retrieves the most relevant document sections using vector search and provides grounded responses using a Large Language Model.

Additionally, the assistant fetches the latest market news related to the user's query, providing both historical document insights and current market information in one interface.

---

## 🎯 Problem Statement

Analyzing company reports and market research documents manually is:

- Time-consuming
- Difficult to search efficiently
- Ineffective for comparing large documents
- Challenging to combine with current market events

Traditional keyword search cannot understand semantic meaning, making information retrieval inefficient.

---

## 💡 Solution

The Market Intelligence Assistant uses a **Hybrid RAG Architecture** that combines:

- Semantic document retrieval
- Large Language Models (Groq)
- Vector Database (ChromaDB)
- Local Sentence Transformer Embeddings
- Real-time Market News (Tavily API)

This enables users to ask natural language questions and receive accurate, context-aware answers supported by document sources.

---

# ✨ Key Features

- 📄 Upload PDF, DOCX, and TXT documents
- 🧠 Automatic document chunking
- 🔍 Semantic similarity search using embeddings
- 📚 ChromaDB vector database
- 🤖 Groq LLM integration for intelligent responses
- 📑 Source attribution for every answer
- 🌐 Real-time market news retrieval using Tavily
- 📊 Interactive Streamlit dashboard
- 🔄 Dynamic document ingestion
- 🏢 Company-aware metadata storage
- ⚡ Fast local embedding generation

---

# 🏗️ System Architecture

```text
                    ┌─────────────────────┐
                    │ Upload Documents    │
                    │ PDF / DOCX / TXT    │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │ Document Loader     │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │ Text Chunking       │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │ Embedding Generation│
                    │ SentenceTransformer │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │ ChromaDB            │
                    │ Vector Database     │
                    └──────────┬──────────┘
                               │
               User Question   │
                     │         │
                     ▼         │
            Query Embedding    │
                     │         │
                     ▼         │
           Semantic Retrieval  │
                     │
                     ▼
             Context Builder
                     │
                     ▼
             Groq Large Language Model
                     │
          ┌──────────┴──────────┐
          ▼                     ▼
 Document-based Answer    Latest Market News
                               (Tavily API)
```

---

# ⚙️ Technology Stack

## Programming Language

- Python

## Frontend

- Streamlit

## Vector Database

- ChromaDB

## Embedding Model

- Sentence Transformers
- all-MiniLM-L6-v2

## Large Language Model

- Groq API

## Market News

- Tavily Search API

## Document Processing

- PyMuPDF
- python-docx

## Machine Learning

- PyTorch
- Transformers

---

# 📂 Project Structure

```text
Market-Intelligence-Assistant/

│
├── frontend/
│   └── app.py
│
├── ingestion/
│   ├── document_loader.py
│   ├── process_uploaded_file.py
│   └── file_manager.py
│
├── rag/
│   ├── embeddings/
│   ├── chunking/
│   ├── retrieval/
│   ├── vectorstore/
│   └── generation/
│
├── services/
│   ├── groq_service.py
│   └── news_service.py
│
├── uploads/
│   ├── company_reports/
│   ├── industry_reports/
│   └── research_papers/
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

# 🔄 Workflow

### Step 1

Upload company reports, annual reports, or research papers.

↓

### Step 2

Extract document text.

↓

### Step 3

Split the document into smaller chunks.

↓

### Step 4

Generate semantic embeddings.

↓

### Step 5

Store embeddings inside ChromaDB.

↓

### Step 6

User asks a business question.

↓

### Step 7

Generate query embedding.

↓

### Step 8

Retrieve the most relevant document chunks.

↓

### Step 9

Build context for the LLM.

↓

### Step 10

Generate an accurate response using Groq.

↓

### Step 11

Retrieve the latest market news using Tavily.

↓

### Step 12

Display:

- AI-generated answer
- Source documents
- Latest market news

---

# 📸 Application Features

- Upload reports
- Process documents
- Ask business questions
- View cited document sources
- Access latest market news
- Interactive dashboard

---

# 📈 Example Questions

- What are BMW's strategic priorities?
- Summarize Tesla's annual report.
- What are Microsoft's AI investments?
- Compare the financial performance discussed in the report.
- What business risks are mentioned?
- Summarize the market outlook.
- What are the latest developments related to this company?

---

# 🔥 Advantages

- Semantic document search
- No model retraining required for new documents
- Dynamic document upload
- Source-grounded responses
- Real-time market information
- Scalable architecture
- Easy to extend for enterprise use

---

# 📊 Current Status

| Module | Status |
|----------|---------|
| Document Upload | ✅ |
| Document Processing | ✅ |
| Text Chunking | ✅ |
| Embedding Generation | ✅ |
| ChromaDB Integration | ✅ |
| Semantic Retrieval | ✅ |
| Groq Integration | ✅ |
| Source Attribution | ✅ |
| Streamlit Dashboard | ✅ |
| Real-time News Retrieval | ✅ |
| Company Metadata Storage | ✅ |
| Metadata-based Retrieval Filtering | 🚧 In Progress |
| Multi-document Support | 🚧 Planned |

---

# 🚀 Future Enhancements

- Multi-document querying
- Advanced metadata filtering
- Company-wise document indexing
- Comparative report analysis
- Financial trend visualization
- Conversation memory
- User authentication
- Cloud deployment (AWS/GCP/Azure)
- REST API integration
- Docker support

---

# 🛠️ Installation

Clone the repository:

```bash
git clone https://github.com/<your-username>/Market-Intelligence-Assistant.git

cd Market-Intelligence-Assistant
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the environment:

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run frontend/app.py
```

---

# 👨‍💻 Author

**Arpan Nandi**

MBA (Data Science & Data Analytics)  
Symbiosis Centre for Information Technology (SCIT)

LinkedIn: *www.linkedin.com/in/arpan-nandi-5a6759203*

GitHub: *https://github.com/arpan000*

---

# ⭐ If you found this project useful

Please consider giving this repository a ⭐ on GitHub.

## Below, I provide how the dashboard look like and provide the answer of user question

<img width="1883" height="839" alt="image" src="https://github.com/user-attachments/assets/395b774d-87dd-49fc-bb80-5c5014c5bc71" />


