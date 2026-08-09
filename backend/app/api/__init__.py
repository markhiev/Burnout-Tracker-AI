from fastapi import APIRouter
from app.api.routes import analysis

# Создаем главный роутер
router = APIRouter()

# Подключаем роуты анализа
router.include_router(
    analysis.router,
    prefix="/api",
    tags=["Analysis"]
)
