from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app.services.analysis_service import AnalysisService
from app.security import get_current_user
from app.models_db import User

router = APIRouter()

@router.get("/history")
async def get_history(
    limit: int = Query(10, ge=1, le=50),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    service = AnalysisService(db)
    history = service.get_history(current_user.id, limit)
    
    return {
        "success": True,
        "data": history,
        "count": len(history)
    }

@router.get("/latest")
async def get_latest(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    service = AnalysisService(db)
    latest = service.get_latest(current_user.id)
    
    if not latest:
        return {
            "success": False,
            "message": "Анализы не найдены"
        }
    
    return {
        "success": True,
        "data": latest
    }
