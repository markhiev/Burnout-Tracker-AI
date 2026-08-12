from fastapi import APIRouter, Depends, Query, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app.security import get_current_user
from app.models_db import User
from app.services.dashboard_service import DashboardService
from app.api.dependencies import (
    require_admin,
    require_hr_or_admin,
    require_authenticated,
    get_visible_user_ids
)

router = APIRouter()

@router.get("/real-stats")
async def get_real_stats(
    current_user: User = Depends(require_authenticated),
    db: Session = Depends(get_db)
):
    service = DashboardService(db)
    visible_ids = get_visible_user_ids(current_user, db)
    stats = service.get_stats_for_users(visible_ids)
    
    if current_user.role in ["hr", "employee"]:
        return {"success": True, "data": stats}
    
    return {"success": True, "data": stats}

@router.get("/trend")
async def get_trend(
    days: int = Query(7, ge=1, le=30),
    current_user: User = Depends(require_authenticated),
    db: Session = Depends(get_db)
):
    service = DashboardService(db)
    visible_ids = get_visible_user_ids(current_user, db)
    trend = service.get_trend_for_users(visible_ids, days)
    return {"success": True, "data": trend, "days": days}

@router.get("/top-risky")
async def get_top_risky(
    limit: int = Query(5, ge=1, le=20),
    current_user: User = Depends(require_authenticated),
    db: Session = Depends(get_db)
):
    """Получение топ-сотрудников с высоким риском"""
    service = DashboardService(db)
    
    # HR и EMPLOYEE не видят конкретных сотрудников
    if current_user.role in ["hr", "employee"]:
        return {
            "success": True,
            "data": [],
            "limit": limit,
            "message": "Доступ к конкретным сотрудникам ограничен"
        }
    
    visible_ids = get_visible_user_ids(current_user, db)
    
    # Если нет доступных пользователей — возвращаем пустой список
    if not visible_ids:
        return {
            "success": True,
            "data": [],
            "limit": limit,
            "message": "Нет доступных пользователей"
        }
    
    top = service.get_top_risky_for_users(visible_ids, limit)
    return {"success": True, "data": top, "limit": limit}

@router.get("/history-summary")
async def get_history_summary(
    limit: int = Query(10, ge=1, le=50),
    current_user: User = Depends(require_authenticated),
    db: Session = Depends(get_db)
):
    service = DashboardService(db)
    visible_ids = get_visible_user_ids(current_user, db)
    history = service.get_history_for_users(visible_ids, limit)
    return {"success": True, "data": history, "count": len(history)}

@router.get("/users")
async def get_all_users(
    current_user: User = Depends(require_admin),
    db: Session = Depends(get_db)
):
    service = DashboardService(db)
    users = service.get_all_users()
    return {"success": True, "data": users}

@router.post("/users/{user_id}/role")
async def update_user_role(
    user_id: int,
    role: str,
    current_user: User = Depends(require_admin),
    db: Session = Depends(get_db)
):
    if role not in ["admin", "hr", "manager", "employee"]:
        raise HTTPException(status_code=400, detail="Неверная роль")
    
    service = DashboardService(db)
    user = service.update_user_role(user_id, role)
    return {"success": True, "data": user}
