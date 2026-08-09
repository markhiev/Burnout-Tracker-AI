"""
Эндпоинты для дашборда
"""

from fastapi import APIRouter
from app.models import DashboardStats

router = APIRouter()

@router.get("/dashboard/stats")
async def get_dashboard_stats():
    """
    Получение статистики для дашборда
    
    Возвращает общую статистику по всем пользователям
    """
    # Здесь можно добавить реальную статистику из БД
    # Пока возвращаем демо-данные
    return DashboardStats(
        total_users=10,
        avg_risk=0.45,
        high_risk_count=3,
        medium_risk_count=4,
        low_risk_count=3,
        total_messages=150,
        risk_trend="stable"
    )
