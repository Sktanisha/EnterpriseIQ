
from fastapi import APIRouter, File, HTTPException, UploadFile
from pypdf.errors import PdfReadError

from app.services.document_service import document_service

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

        result = document_service.extract_text(
            filename=file.filename,
            file_content=content
        )

        return {
            "message": "Document uploaded and text extracted successfully.",
            "document": result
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
