from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import router
from app.database import engine
from app.models_db import Base

# Создаем таблицы
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Burnout Tracker AI",
    description="API для анализа риска выгорания",
    version="1.0.0",
    docs_url="/docs"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)

@app.get("/health")
async def health():
    return {"status": "healthy", "version": "1.0.0", "ml_loaded": True}