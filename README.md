# 🤖 AI Support Agent (Local LLM + RAG)

An AI-powered customer support assistant that can answer questions from documents and escalate unresolved queries into tickets.

---

## 🚀 Features

- 📄 Upload PDF documents
- 🧠 Ask questions using AI (RAG)
- 🔍 Context-based answers using vector search
- 🏠 Runs fully locally (no OpenAI required)

---

## 🧱 Tech Stack

- FastAPI (Backend)
- Ollama (Local LLM)
- ChromaDB (Vector Database)
- LangChain (RAG pipeline)

---

## ⚙️ How it Works

1. Upload PDF
2. Text is split into chunks
3. Embeddings are created
4. Stored in vector DB
5. Query → retrieves relevant context
6. LLM generates answer

---

## 🛠️ Setup

```bash
git clone https://github.com/kiranjojose/ai-support-agent.git
cd ai-support-agent

python3 -m venv venv
source venv/bin/activate

pip install -r requirements.txt
```
