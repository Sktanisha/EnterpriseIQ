
from openai import OpenAI

from app.core.config import (
    AI_PROVIDER,
    NVIDIA_API_KEY,
    OPENAI_API_KEY,
)


class AIService:

    def __init__(self):
        if AI_PROVIDER == "nvidia":
            self.client = OpenAI(
                api_key=NVIDIA_API_KEY,
                base_url="https://integrate.api.nvidia.com/v1"
            )
            self.model = "nvidia/nemotron-3.5-lightning-30b-a3b"

        elif AI_PROVIDER == "openai":
            self.client = OpenAI(
                api_key=OPENAI_API_KEY
            )
            self.model = "gpt-4.1-mini"

        else:
            raise ValueError("Unsupported AI provider")

    def generate_response(self, message: str) -> str:

        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {
                    "role": "user",
                    "content": message
                }
            ],
            max_tokens=2048,
            temperature=0.6
        )

        choice = response.choices[0]
        answer = choice.message.content

        print("AI provider:", AI_PROVIDER)
        print("Model:", self.model)
        print("Finish reason:", choice.finish_reason)
        print("Answer received:", bool(answer))
        print("Token usage:", response.usage)

        if not answer:
            raise RuntimeError(
                "AI model returned an empty response."
            )

        return answer


ai_service = AIService()
