from fastapi import FastAPI, UploadFile, File
from app.rag import load_and_store, ask_question

app = FastAPI()

@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    file_path = f"data/{file.filename}"
    
    with open(file_path, "wb") as f:
        f.write(await file.read())

    load_and_store(file_path)
    return {"message": "PDF processed successfully"}

@app.get("/ask")
def ask(query: str):
    answer = ask_question(query)
    return {"answer": answer}