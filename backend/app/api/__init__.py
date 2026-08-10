from fastapi import APIRouter
from app.api.routes import analysis, dashboard
from app.api.routes.auth import router as auth_router

router = APIRouter()

router.include_router(analysis.router, prefix="/api", tags=["Analysis"])
router.include_router(dashboard.router, prefix="/api", tags=["Dashboard"])
router.include_router(auth_router, prefix="/api", tags=["Authentication"])
