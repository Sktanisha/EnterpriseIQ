
from sentence_transformers import SentenceTransformer


class LocalEmbeddingService:

    def __init__(self):
        self.model_name = "BAAI/bge-small-en-v1.5"

        self.model = SentenceTransformer(
            self.model_name
        )

    def generate_embeddings(
        self,
        texts: list[str],
        input_type: str = "passage"
    ) -> list[list[float]]:

        if input_type not in ("passage", "query"):
            raise ValueError(
                "input_type must be passage or query"
            )

        if not texts:
            return []

        embeddings = self.model.encode(
            texts,
            normalize_embeddings=True,
            convert_to_numpy=True
        )

        return embeddings.tolist()


local_embedding_service = LocalEmbeddingService()
