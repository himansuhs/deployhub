
from fastapi import APIRouter

router = APIRouter()


@router.get("/healthy")
def health_check():
    return {
        "status": "healthy",
        "service": "deployhub-backend"
    }
