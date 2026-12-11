
import chromadb
from pathlib import Path
from uuid import uuid4

from app.rag.embeddings import embedding_service


# Persistent database location
DB_PATH = Path(__file__).resolve().parents[2] / "chroma_db"

client = chromadb.PersistentClient(path=str(DB_PATH))

collection = client.get_or_create_collection(
    name="enterpriseiq_documents",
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

        embeddings = embedding_service.generate_embeddings(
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

        query_embedding = embedding_service.generate_embeddings(
            [query],
            input_type="query"
        )[0]

        results = collection.query(
            query_embeddings=[query_embedding],
            n_results=min(top_k, collection.count())
        )

        return results


vector_store = VectorStore()
