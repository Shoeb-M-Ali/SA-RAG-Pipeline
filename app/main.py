from fastapi import FastAPI, UploadFile, File
from app.config import UPLOAD_DIR
from app.ingest import ingest_pdf
from app.rag import query

app = FastAPI(title="Private PDF RAG")


@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    """Upload a PDF file and ingest it into the vector database."""
    file_path = UPLOAD_DIR / file.filename
    with open(file_path, "wb") as f:
        f.write(await file.read())

    doc_id = ingest_pdf(file_path)

    return {"status": "success", "doc_id": doc_id, "filename": file.filename}


@app.get("/ask")
async def ask(q: str):
    """Ask a question and get an answer from the RAG system."""
    return query(q)
