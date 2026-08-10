from fastapi import APIRouter
from app.api.routes.auth import auth

router = APIRouter()
router.include_router(auth.router, prefix="/auth", tags=["Authentication"])
