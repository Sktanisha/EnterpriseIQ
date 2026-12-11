
import re


class TextProcessingService:

    def clean_text(self, text: str) -> str:
        # Normalize line endings
        text = text.replace("\r\n", "\n").replace("\r", "\n")

        # Remove unnecessary spaces and tabs
        text = re.sub(r"[ \t]+", " ", text)

        # Remove excessive blank lines
        text = re.sub(r"\n{3,}", "\n\n", text)

        return text.strip()

    def chunk_text(
        self,
        text: str,
        chunk_size: int = 500,
        chunk_overlap: int = 100
    ) -> list:

        if chunk_size <= 0:
            raise ValueError("Chunk size must be positive.")

        if chunk_overlap < 0 or chunk_overlap >= chunk_size:
            raise ValueError(
                "Chunk overlap must be non-negative and smaller than chunk size."
            )

        text = self.clean_text(text)

        if not text:
            return []

        chunks = []
        start = 0

        while start < len(text):
            end = min(start + chunk_size, len(text))

            # Prefer breaking at a word boundary
            if end < len(text):
                split_position = text.rfind(" ", start, end)

                if split_position > start:
                    end = split_position

            chunk = text[start:end].strip()

            if chunk:
                chunks.append({
                    "chunk_index": len(chunks),
                    "text": chunk,
                    "start_char": start,
                    "end_char": end
                })

            if end >= len(text):
                break

            start = end - chunk_overlap

        return chunks


text_processing_service = TextProcessingService()
