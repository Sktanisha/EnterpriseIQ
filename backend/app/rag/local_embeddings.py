
from sentence_transformers import SentenceTransformer


class LocalEmbeddingService:

    def __init__(self):
        self.model_name = "BAAI/bge-small-en-v1.5"

        print(f"Loading embedding model: {self.model_name}")

        self.model = SentenceTransformer(
            self.model_name
        )

        print("Local embedding model loaded successfully.")

    def generate_embeddings(
        self,
        texts: list[str],
        input_type: str = "passage"
    ) -> list[list[float]]:

        # Validate input type
        if input_type not in ("passage", "query"):
            raise ValueError(
                "input_type must be 'passage' or 'query'."
            )

        # Handle empty input
        if not texts:
            return []

        # Validate text inputs
        if not all(
            isinstance(text, str) and text.strip()
            for text in texts
        ):
            raise ValueError(
                "All inputs must be non-empty strings."
            )

        # Apply BGE query instruction only to search queries
        if input_type == "query":
            texts = [
                "Represent this sentence for searching relevant passages: "
                + text
                for text in texts
            ]

        # Generate normalized embeddings
        embeddings = self.model.encode(
            texts,
            normalize_embeddings=True,
            convert_to_numpy=True,
            show_progress_bar=False
        )

        return embeddings.tolist()


# Create a reusable service instance
local_embedding_service = LocalEmbeddingService()
