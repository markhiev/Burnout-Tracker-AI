from fastapi import APIRouter
from app.api.routes import analysis, dashboard
from app.api.routes.auth import router as auth_router
from app.api.routes import analyses
from app.api.routes import chat

router = APIRouter()

router.include_router(analysis.router, prefix="/api", tags=["Analysis"])
router.include_router(dashboard.router, prefix="/api/dashboard", tags=["Dashboard"])
router.include_router(auth_router, prefix="/api", tags=["Authentication"])
router.include_router(analyses.router, prefix="/api/analyses", tags=["History"])
router.include_router(chat.router, prefix="/api", tags=["Chat"])
