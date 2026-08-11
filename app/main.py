from fastapi import FastAPI
from app.api.routes import router as api_router

app = FastAPI(
    title="Email RAG Microservice",
    description="Autonomous Agent for Email Triage and RAG",
    version="1.0.0"
)

app.include_router(api_router, prefix="/api/v1")

@app.get("/")
async def root():
    """
    Health check endpoint to verify the service is up.
    """
    return {
        "status": "healthy", 
        "message": "Email Agent API is running!",
        "version": "1.0.0"
    }