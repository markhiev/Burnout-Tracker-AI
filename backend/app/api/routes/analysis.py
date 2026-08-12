"""
Эндпоинты для анализа сообщений
"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.models import (
    AnalysisRequest,
    FullAnalysisResponse,
    AnalysisResponse
)
from app.services.analysis_service import AnalysisService
from app.database import get_db
from app.security import get_current_user
from app.models_db import User

router = APIRouter()

@router.post("/analyze", response_model=FullAnalysisResponse)
async def analyze_messages(
    request: AnalysisRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Полный анализ сообщений с использованием ML и сохранением в БД
    """
    try:
        service = AnalysisService(db)
        messages = [msg.dict() for msg in request.messages]
        result = service.analyze_messages(messages, current_user.id)
        
        return FullAnalysisResponse(
            success=result["success"],
            results=result.get("results", []),
            stats=result.get("stats", {}),
            error=result.get("error")
        )
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Ошибка при анализе: {str(e)}"
        )

@router.post("/analyze/demo", response_model=FullAnalysisResponse)
async def analyze_demo(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Анализ демо-данных с сохранением в БД
    """
    import json
    from pathlib import Path
    
    demo_path = Path(__file__).parent.parent.parent / "data" / "demo_messages.json"
    
    if not demo_path.exists():
        raise HTTPException(status_code=404, detail="Демо-данные не найдены")
    
    with open(demo_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    service = AnalysisService(db)
    result = service.analyze_messages(data, current_user.id)
    
    return FullAnalysisResponse(
        success=result["success"],
        results=result.get("results", []),
        stats=result.get("stats", {}),
        error=result.get("error")
    )

@router.get("/analyze/status")
async def analyze_status():
    """Проверка статуса сервиса анализа"""
    return {
        "status": "ready",
        "version": "1.0.0",
        "features": ["тональность", "стресс", "риск-скоринг", "рекомендации"]
    }
