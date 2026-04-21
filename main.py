from fastapi import FastAPI
from core.config import settings
from core.logger import setup_logging, logger
from api.v1.router import api_router
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import os

# App startup: Initialize structured production logger
setup_logging()

from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    logger.info("application_startup", project_name=settings.PROJECT_NAME, url=settings.OLLAMA_BASE_URL)
    yield
    # Shutdown
    logger.info("application_shutdown")

app = FastAPI(
    title=settings.PROJECT_NAME,
    openapi_url=f"{settings.API_V1_STR}/openapi.json",
    description="Production-ready Gen AI Microservice for CV vs Job Description Matching.",
    version="1.0.0",
    lifespan=lifespan
)

# Enable CORS for development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify the exact origin
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include the main versioned router containing all endpoints
app.include_router(api_router, prefix=settings.API_V1_STR)

# Serve Frontend Static Files
frontend_path = os.path.join(os.path.dirname(__file__), "frontend/dist")

if os.path.exists(frontend_path):
    app.mount("/", StaticFiles(directory=frontend_path, html=True), name="frontend")
    
    @app.get("/{full_path:path}")
    async def serve_spa(full_path: str):
        # Serve index.html for any path that doesn't match a static file or API route
        # This is essential for SPA routing (React Router)
        return FileResponse(os.path.join(frontend_path, "index.html"))
else:
    logger.warning("frontend_not_found", path=frontend_path)

@app.get("/health", tags=["Health"])
async def health_check():
    """Liveness probe for infrastructure like Kubernetes"""
    return {"status": "ok", "service": settings.PROJECT_NAME}

if __name__ == "__main__":
    import uvicorn
    # Changed port to 8085 to guarantee it doesn't collide with Django or previous runs
    uvicorn.run("main:app", host="0.0.0.0", port=8085, reload=True)
