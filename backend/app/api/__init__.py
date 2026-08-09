from fastapi import APIRouter
from app.api.routes import analysis, dashboard

router = APIRouter()

# Подключаем роуты
router.include_router(
    analysis.router,
    prefix="/api",
    tags=["Analysis"]
)

router.include_router(
    dashboard.router,
    prefix="/api",
    tags=["Dashboard"]
)
