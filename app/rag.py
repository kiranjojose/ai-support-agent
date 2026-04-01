from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import OllamaEmbeddings
from langchain_community.llms import Ollama
import os

DB_PATH = "./db"


def load_and_store(pdf_path: str):
    # Load PDF
    loader = PyPDFLoader(pdf_path)
    docs = loader.load()

    # Split into chunks
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )
    chunks = splitter.split_documents(docs)

    # Create embeddings
    embeddings = OllamaEmbeddings(model="llama3")

    # Store in Chroma
    db = Chroma.from_documents(
        chunks,
        embeddings,
        persist_directory=DB_PATH
    )

    db.persist()
    return db


def ask_question(query: str):
    # Load existing DB
    embeddings = OllamaEmbeddings(model="llama3")

    db = Chroma(
        persist_directory=DB_PATH,
        embedding_function=embeddings
    )

    # Retrieve relevant chunks
    docs = db.similarity_search(query, k=3)

    if not docs:
        return "No relevant information found."

    context = "\n\n".join([doc.page_content for doc in docs])

    # LLM
    llm = Ollama(model="llama3")

    prompt = f"""
You are a helpful assistant.

Answer ONLY using the context below.
If the answer is not in the context, say "I don't know".

Context:
{context}

Question:
{query}
"""

    response = llm.invoke(prompt)
    return response