from app.api.documents import router as documents_router
from fastapi import FastAPI
from app.api.chat import router as chat_router

app = FastAPI(
    title="EnterpriseIQ API",
    description="Enterprise AI Knowledge and Workflow Agent",
    version="1.0.0"
)

app.include_router(
    chat_router,
    prefix="/api/v1",
    tags=["AI Chat"]
)
app.include_router(
    documents_router,
    prefix="/api/v1",
    tags=["Documents"]
)

@app.get("/")
def home():
    return {
        "message": "Welcome to EnterpriseIQ",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }
