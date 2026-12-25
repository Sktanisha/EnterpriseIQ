
from openai import OpenAI
from app.core.config import NVIDIA_API_KEY


class EmbeddingService:

    def __init__(self):
        self.client = OpenAI(
            base_url="https://integrate.api.nvidia.com/v1",
            api_key=NVIDIA_API_KEY
        )

        self.model = "nvidia/nemotron-3.5-embed-1b"

    def generate_embeddings(
        self,
        texts: list[str],
        input_type: str = "passage"
    ) -> list[list[float]]:

        if input_type not in ("passage", "query"):
            raise ValueError("input_type must be passage or query")

        if not texts:
            return []

        try:
            response = self.client.embeddings.create(
                model=self.model,
                input=texts,
                encoding_format="float",
                extra_body={
                    "input_type": input_type,
                    "truncate": "END"
                }
            )

        except Exception as exc:
            print("\n===== NVIDIA EMBEDDING ERROR =====")
            print("Error:", repr(exc))
            print("Response body:", getattr(exc, "body", None))
            print("Status code:", getattr(exc, "status_code", None))
            print("==================================\n")
            raise

        return [
            item.embedding
            for item in response.data
        ]


embedding_service = EmbeddingService()
