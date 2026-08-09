"""
Сервис для анализа сообщений
Объединяет ML и бизнес-логику
"""

from typing import List, Dict
import numpy as np
from datetime import datetime

from app.models import (
    Message,
    FullAnalysisResponse,
    UserRiskAnalysis,
    DashboardStats,
    RiskBreakdown
)
from app.core.analyzer import BurnoutAnalyzer

class AnalysisService:
    def __init__(self):
        self.analyzer = BurnoutAnalyzer()
        print("✅ AnalysisService инициализирован")
    
    def analyze_messages(self, messages: List[Message]) -> FullAnalysisResponse:
        """
        Полный анализ сообщений с ML
        """
        if not messages:
            return FullAnalysisResponse(
                success=False,
                results=[],
                stats=DashboardStats(
                    total_users=0,
                    avg_risk=0,
                    high_risk_count=0,
                    medium_risk_count=0,
                    low_risk_count=0,
                    total_messages=0
                ),
                error="Нет сообщений для анализа"
            )
        
        try:
            # Конвертируем в dict для ML
            messages_dict = [msg.dict() for msg in messages]
            
            # === 1. ML анализ ===
            ml_results = self.analyzer.analyze_users(messages_dict)
            
            # === 2. Конвертируем в Pydantic модели ===
            results = []
            for r in ml_results:
                breakdown = RiskBreakdown(
                    sentiment_risk=r['breakdown']['sentiment_risk'],
                    stress_score=r['breakdown']['stress_score'],
                    activity_risk=r['breakdown'].get('activity_risk', 0.0)
                )
                
                user_analysis = UserRiskAnalysis(
                    user_id=r['user_id'],
                    risk_score=r['risk_score'],
                    level=r['level'],
                    color=r['color'],
                    breakdown=breakdown,
                    total_messages=r['total_messages'],
                    timestamp=r['timestamp'],
                    recommendations=r.get('recommendations', [])
                )
                results.append(user_analysis)
            
            # === 3. Рассчитываем статистику ===
            stats = self._calculate_stats(results)
            
            return FullAnalysisResponse(
                success=True,
                results=results,
                stats=stats
            )
            
        except Exception as e:
            return FullAnalysisResponse(
                success=False,
                results=[],
                stats=DashboardStats(
                    total_users=0,
                    avg_risk=0,
                    high_risk_count=0,
                    medium_risk_count=0,
                    low_risk_count=0,
                    total_messages=0
                ),
                error=f"Ошибка при анализе: {str(e)}"
            )
    
    def analyze_demo(self) -> FullAnalysisResponse:
        """Анализ демо-данных"""
        import json
        from pathlib import Path
        
        demo_path = Path(__file__).parent.parent / "data" / "demo_messages.json"
        
        if not demo_path.exists():
            return FullAnalysisResponse(
                success=False,
                results=[],
                stats=DashboardStats(
                    total_users=0,
                    avg_risk=0,
                    high_risk_count=0,
                    medium_risk_count=0,
                    low_risk_count=0,
                    total_messages=0
                ),
                error="Демо-данные не найдены"
            )
        
        with open(demo_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        messages = [Message(**item) for item in data]
        return self.analyze_messages(messages)
    
    def _calculate_stats(self, results: List[UserRiskAnalysis]) -> DashboardStats:
        """Расчет статистики для дашборда"""
        if not results:
            return DashboardStats(
                total_users=0,
                avg_risk=0,
                high_risk_count=0,
                medium_risk_count=0,
                low_risk_count=0,
                total_messages=0
            )
        
        # Основные метрики
        total_users = len(results)
        avg_risk = round(np.mean([r.risk_score for r in results]), 2)
        high_risk_count = sum(1 for r in results if r.level == 'high')
        medium_risk_count = sum(1 for r in results if r.level == 'medium')
        low_risk_count = sum(1 for r in results if r.level == 'low')
        total_messages = sum(r.total_messages for r in results)
        
        # Определяем тренд
        if avg_risk > 0.6:
            risk_trend = "increasing"
        elif avg_risk < 0.3:
            risk_trend = "decreasing"
        else:
            risk_trend = "stable"
        
        return DashboardStats(
            total_users=total_users,
            avg_risk=avg_risk,
            high_risk_count=high_risk_count,
            medium_risk_count=medium_risk_count,
            low_risk_count=low_risk_count,
            total_messages=total_messages,
            risk_trend=risk_trend
        )
