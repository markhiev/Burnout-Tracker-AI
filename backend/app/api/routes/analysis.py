"""
Эндпоинты для анализа сообщений
"""

from fastapi import APIRouter, HTTPException
from typing import List

from app.models import (
    AnalysisRequest,
    FullAnalysisResponse,
    AnalysisResponse
)
from app.services.analysis_service import AnalysisService

router = APIRouter()

# Создаем сервис (один экземпляр на всё приложение)
analysis_service = AnalysisService()

@router.post("/analyze", response_model=FullAnalysisResponse)
async def analyze_messages(request: AnalysisRequest):
    """
    Полный анализ сообщений с использованием ML
    
    Принимает список сообщений и возвращает:
    - Риск выгорания для каждого пользователя
    - Статистику по всем пользователям
    - Персонализированные рекомендации
    """
    try:
        return analysis_service.analyze_messages(request.messages)
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Ошибка при анализе: {str(e)}"
        )

@router.post("/analyze/demo", response_model=FullAnalysisResponse)
async def analyze_demo():
    """
    Анализ демо-данных
    
    Использует встроенный набор сообщений для демонстрации
    """
    try:
        return analysis_service.analyze_demo()
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Ошибка при анализе демо-данных: {str(e)}"
        )

@router.get("/analyze/status")
async def analyze_status():
    """Проверка статуса сервиса анализа"""
    return {
        "status": "ready",
        "version": "1.0.0",
        "ml_loaded": analysis_service.analyzer.sentiment.loaded,
        "features": ["тональность", "стресс", "риск-скоринг", "рекомендации"]
    }
