from pydantic import BaseModel
from typing import List, Optional, Dict
from datetime import datetime

# === ВХОДНЫЕ ДАННЫЕ ===

class Message(BaseModel):
    """Одно сообщение из чата"""
    user_id: str
    text: str
    timestamp: str

class AnalysisRequest(BaseModel):
    """Запрос на анализ"""
    messages: List[Message]

# === ВЫХОДНЫЕ ДАННЫЕ (ML) ===

class RiskBreakdown(BaseModel):
    """Разбор риска по компонентам"""
    sentiment_risk: float
    stress_score: float
    activity_risk: Optional[float] = 0.0

class UserRiskAnalysis(BaseModel):
    """Анализ риска для одного пользователя"""
    user_id: str
    risk_score: float
    level: str  # low, medium, high
    color: str
    breakdown: RiskBreakdown
    total_messages: int
    timestamp: str
    recommendations: List[str] = []

class DashboardStats(BaseModel):
    """Статистика для дашборда"""
    total_users: int
    avg_risk: float
    high_risk_count: int
    medium_risk_count: int
    low_risk_count: int
    total_messages: int
    risk_trend: str = "stable"

class FullAnalysisResponse(BaseModel):
    """Полный ответ на анализ"""
    success: bool
    results: List[UserRiskAnalysis]
    stats: DashboardStats
    error: Optional[str] = None

# === ОТВЕТЫ API ===

class AnalysisResponse(BaseModel):
    """Базовый ответ (для обратной совместимости)"""
    success: bool
    message: str
    total_messages: int
    unique_users: int
    error: Optional[str] = None

class HealthResponse(BaseModel):
    """Ответ на health check"""
    status: str
    version: str
    ml_loaded: bool

class StatusResponse(BaseModel):
    """Статус сервиса"""
    status: str
    version: str
    features: List[str]
