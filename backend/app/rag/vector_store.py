
import chromadb
from pathlib import Path
from uuid import uuid4

from app.rag.local_embeddings import local_embedding_service


# Persistent database location
DB_PATH = Path(__file__).resolve().parents[2] / "chroma_db"

client = chromadb.PersistentClient(path=str(DB_PATH))


# Preserve the original NVIDIA collection
legacy_collection = client.get_or_create_collection(
    name="enterpriseiq_documents",
    metadata={"hnsw:space": "cosine"}
)


# New collection for local BGE embeddings
collection = client.get_or_create_collection(
    name="enterpriseiq_documents_bge",
    metadata={"hnsw:space": "cosine"}
)


class VectorStore:

    def add_documents(
        self,
        chunks: list[dict],
        filename: str
    ) -> dict:

        if not chunks:
            return {"stored_count": 0}

        texts = [chunk["text"] for chunk in chunks]

        embeddings = local_embedding_service.generate_embeddings(
            texts,
            input_type="passage"
        )

        document_id = str(uuid4())

        ids = [
            f"{document_id}_{chunk['chunk_index']}"
            for chunk in chunks
        ]

        metadatas = [
            {
                "filename": filename,
                "document_id": document_id,
                "chunk_index": chunk["chunk_index"],
                "start_char": chunk["start_char"],
                "end_char": chunk["end_char"]
            }
            for chunk in chunks
        ]

        collection.add(
            ids=ids,
            documents=texts,
            embeddings=embeddings,
            metadatas=metadatas
        )

        return {
            "document_id": document_id,
            "filename": filename,
            "stored_count": len(chunks)
        }

    def search(
        self,
        query: str,
        top_k: int = 3
    ) -> dict:

        if not query.strip():
            raise ValueError("Search query cannot be empty.")

        if top_k < 1:
            raise ValueError("top_k must be at least 1.")

        document_count = collection.count()

        if document_count == 0:
            return {
                "documents": [[]],
                "metadatas": [[]],
                "distances": [[]]
            }

        query_embedding = local_embedding_service.generate_embeddings(
            [query],
            input_type="query"
        )[0]

        results = collection.query(
            query_embeddings=[query_embedding],
            n_results=min(top_k, document_count)
        )

        return results


vector_store = VectorStore()
