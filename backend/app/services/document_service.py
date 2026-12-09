
from io import BytesIO
from pathlib import Path

from pypdf import PdfReader


class DocumentService:

    SUPPORTED_EXTENSIONS = {".pdf", ".txt"}

    def extract_text(self, filename: str, file_content: bytes) -> dict:
        extension = Path(filename).suffix.lower()

        if extension not in self.SUPPORTED_EXTENSIONS:
            raise ValueError("Only PDF and TXT files are supported.")

        if not file_content:
            raise ValueError("The uploaded file is empty.")

        if extension == ".pdf":
            text, page_count = self._extract_pdf(file_content)
        else:
            text = self._extract_txt(file_content)
            page_count = None

        if not text.strip():
            raise ValueError(
                "No readable text found. Scanned PDFs may require OCR."
            )

        return {
            "filename": Path(filename).name,
            "file_type": extension,
            "page_count": page_count,
            "text": text.strip(),
            "character_count": len(text.strip())
        }

    def _extract_pdf(self, file_content: bytes) -> tuple:
        reader = PdfReader(BytesIO(file_content))

        pages = []
        for page in reader.pages:
            pages.append(page.extract_text() or "")

        return "\n".join(pages), len(reader.pages)

    def _extract_txt(self, file_content: bytes) -> str:
        return file_content.decode("utf-8-sig")


document_service = DocumentService()
