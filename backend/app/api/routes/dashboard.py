from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from app.database import get_db
from app.security import get_current_user
from app.models_db import User
from app.services.dashboard_service import DashboardService

router = APIRouter()

@router.get("/real-stats")
async def get_real_stats(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Получение реальной статистики из БД"""
    service = DashboardService(db)
    stats = service.get_stats(current_user.id)
    return {"success": True, "data": stats}

@router.get("/trend")
async def get_trend(
    days: int = Query(7, ge=1, le=30),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Получение тренда риска за последние N дней"""
    service = DashboardService(db)
    trend = service.get_trend(current_user.id, days)
    return {"success": True, "data": trend, "days": days}

@router.get("/top-risky")
async def get_top_risky(
    limit: int = Query(5, ge=1, le=20),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Получение топ-сотрудников с высоким риском"""
    service = DashboardService(db)
    top = service.get_top_risky(current_user.id, limit)
    return {"success": True, "data": top, "limit": limit}

@router.get("/history-summary")
async def get_history_summary(
    limit: int = Query(10, ge=1, le=50),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Получение краткой истории анализов"""
    service = DashboardService(db)
    history = service.get_history_summary(current_user.id, limit)
    return {"success": True, "data": history, "count": len(history)}
