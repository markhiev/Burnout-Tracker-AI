"""
Главное приложение FastAPI
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import router
from app.models import HealthResponse

app = FastAPI(
    title="Burnout Tracker AI",
    description="API для анализа риска выгорания сотрудников",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Настройка CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Подключаем все роуты
app.include_router(router)

@app.get("/")
async def root():
    """Корневой эндпоинт"""
    return {
        "name": "Burnout Tracker AI",
        "version": "1.0.0",
        "status": "online",
        "docs": "/docs",
        "health": "/health"
    }

@app.get("/health", response_model=HealthResponse)
async def health():
    """Проверка здоровья сервиса"""
    return HealthResponse(
        status="healthy",
        version="1.0.0",
        ml_loaded=True
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
