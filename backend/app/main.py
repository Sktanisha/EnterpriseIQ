
from fastapi import FastAPI

app = FastAPI(
    title="EnterpriseIQ API",
    description="Enterprise AI Knowledge and Workflow Agent",
    version="1.0.0"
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
