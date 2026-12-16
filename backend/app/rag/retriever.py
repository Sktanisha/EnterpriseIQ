
from app.rag.vector_store import vector_store


class Retriever:

    # Initial threshold based on our first retrieval tests.
    # Lower cosine distance means a stronger match.
    MAX_DISTANCE = 0.60

    def retrieve(
        self,
        question: str,
        top_k: int = 3
    ) -> list[dict]:

        if not question.strip():
            raise ValueError("Question cannot be empty.")

        results = vector_store.search(
            query=question,
            top_k=top_k
        )

        retrieved_documents = []

        documents = results.get("documents", [[]])[0]
        metadatas = results.get("metadatas", [[]])[0]
        distances = results.get("distances", [[]])[0]

        for text, metadata, distance in zip(
            documents,
            metadatas,
            distances
        ):

            # Reject weakly relevant chunks
            if distance > self.MAX_DISTANCE:
                continue

            retrieved_documents.append({
                "text": text,
                "source": metadata.get("filename"),
                "document_id": metadata.get("document_id"),
                "chunk_index": metadata.get("chunk_index"),
                "relevance_distance": distance
            })

        return retrieved_documents


retriever = Retriever()
