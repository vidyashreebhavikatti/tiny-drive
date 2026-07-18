from fastapi import FastAPI

app = FastAPI(
    title="Tiny Drive API",
    description="A production-inspired Google Drive clone built with FastAPI, PostgreSQL, and MinIO.",
    version="1.0.0",
)


@app.get("/", tags=["Root"])
async def root():
    return {
        "message": "Welcome to Tiny Drive API 🚀",
        "docs": "/docs",
        "health": "/health",
    }


@app.get("/health", tags=["Health"])
async def health_check():
    return {
        "status": "healthy",
        "service": "tiny-drive",
    }
