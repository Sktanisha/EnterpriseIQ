
import os
from dotenv import load_dotenv

load_dotenv()

AI_PROVIDER = os.getenv("AI_PROVIDER", "nvidia").lower()

NVIDIA_API_KEY = os.getenv("NVIDIA_API_KEY")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

if AI_PROVIDER == "nvidia" and not NVIDIA_API_KEY:
    raise ValueError("NVIDIA_API_KEY is missing from .env")

if AI_PROVIDER == "openai" and not OPENAI_API_KEY:
    raise ValueError("OPENAI_API_KEY is missing from .env")

if AI_PROVIDER not in ("nvidia", "openai"):
    raise ValueError("Unsupported AI_PROVIDER. Use nvidia or openai.")
