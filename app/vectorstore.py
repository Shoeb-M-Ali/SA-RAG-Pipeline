from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings
from app.config import CHROMA_DIR

emb = OllamaEmbeddings(model="mxbai-embed-large")

vs = Chroma(
    collection_name="documents",
    embedding_function=emb,
    persist_directory=str(CHROMA_DIR),
)
