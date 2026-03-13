from pathlib import Path
from uuid import uuid4
from pypdf import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from app.vectorstore import vs
from app.config import UPLOAD_DIR, CHUNK_SIZE, CHUNK_OVERLAP


def extract_text_from_pdf(path: Path) -> str:
    reader = PdfReader(str(path))
    return "\n\n".join(page.extract_text() or "" for page in reader.pages)


def ingest_pdf(file_path: Path) -> str:
    doc_id = str(uuid4())
    text = extract_text_from_pdf(file_path)

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
    )
    chunks = splitter.split_text(text)

    metadatas = [
        {"doc_id": doc_id, "chunk": i, "filename": file_path.name}
        for i in range(len(chunks))
    ]

    vs.add_texts(chunks, metadatas=metadatas)
    vs.persist()

    return doc_id
