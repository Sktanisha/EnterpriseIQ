from app.rag.vector_store import vector_store
from fastapi import APIRouter, File, HTTPException, UploadFile
from pypdf.errors import PdfReadError

from app.services.document_service import document_service
from app.services.text_processing import text_processing_service

router = APIRouter()

MAX_FILE_SIZE = 10 * 1024 * 1024  # 10 MB


@router.post("/documents/upload")
async def upload_document(file: UploadFile = File(...)):

    if not file.filename:
        raise HTTPException(
            status_code=400,
            detail="Filename is required."
        )

    try:
        content = await file.read(MAX_FILE_SIZE + 1)

        if len(content) > MAX_FILE_SIZE:
            raise HTTPException(
                status_code=413,
                detail="File is too large. Maximum size is 10 MB."
            )

        # Extract document text
        document = document_service.extract_text(
            filename=file.filename,
            file_content=content
        )

        # Clean extracted text
        cleaned_text = text_processing_service.clean_text(
            document["text"]
        )

        # Split cleaned text into chunks
        chunks = text_processing_service.chunk_text(
            cleaned_text,
            chunk_size=500,
            chunk_overlap=100
        )

        storage_result = vector_store.add_documents(
            chunks=chunks,
            filename=document["filename"]
        )

        return {
            "message": "Document processed and stored successfully.",
            "document": {
                "filename": document["filename"],
                "file_type": document["file_type"],
                "page_count": document["page_count"],
                "character_count": len(cleaned_text),
                "chunk_count": len(chunks)
            },
            "storage": storage_result,
            "chunks": chunks
        }

    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))

    except PdfReadError:
        raise HTTPException(
            status_code=400,
            detail="The PDF file could not be read."
        )

    finally:
        await file.close()
