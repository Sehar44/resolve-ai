from pathlib import Path

from langchain_qdrant import QdrantVectorStore


from app.rag.embeddings import get_embeddings
from app.rag.ingestion import load_and_chunk_documents


BASE_DIR = Path(__file__).resolve().parents[2]

QDRANT_PATH= BASE_DIR / "data" / "qdrant_db"

COLLECTION_NAME = "resolveai_knowledge"

def create_vector_store():
    chunks = load_and_chunk_documents()
    if not chunks:
        raise ValueError("No documents found to ingest.")
    embeddings = get_embeddings()

    vector_store = QdrantVectorStore.from_documents(
        documents=chunks,
        embedding=embeddings,
        path=str(QDRANT_PATH),
        collection_name=COLLECTION_NAME
    )
    return vector_store

def get_vector_store():
    embeddings=get_embeddings()
    vector_store = QdrantVectorStore.from_existing_collection(
        embedding=embeddings,
        path=str(QDRANT_PATH),
        collection_name=COLLECTION_NAME
    )
    return vector_store