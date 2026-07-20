from fastapi import APIRouter

router = APIRouter(tags=["Health"])


@router.get("/")
async def root():
    return {
        "message": "Welcome to Tiny Drive API 🚀",
        "docs": "/docs",
        "health": "/health",
    }


@router.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "service": "tiny-drive",
    }