from sqlalchemy.orm import Session
from sqlalchemy import func, desc
from datetime import datetime, timedelta
from typing import List, Dict, Optional
from app.models_db import Analysis, User
from app.crud import get_user_analyses

class DashboardService:
    def __init__(self, db: Session):
        self.db = db
    
    def get_stats_for_users(self, user_ids: List[int]) -> Dict:
        if not user_ids:
            return {
                "total_analyses": 0,
                "total_messages": 0,
                "avg_risk": 0,
                "high_risk_count": 0,
                "medium_risk_count": 0,
                "low_risk_count": 0,
                "last_analysis_date": None,
                "last_analysis_id": None
            }
        
        analyses = self.db.query(Analysis).filter(
            Analysis.user_id.in_(user_ids)
        ).order_by(Analysis.created_at.desc()).all()
        
        if not analyses:
            return {
                "total_analyses": 0,
                "total_messages": 0,
                "avg_risk": 0,
                "high_risk_count": 0,
                "medium_risk_count": 0,
                "low_risk_count": 0,
                "last_analysis_date": None,
                "last_analysis_id": None
            }
        
        total_analyses = len(analyses)
        total_messages = sum(a.total_messages for a in analyses)
        avg_risk = sum(a.avg_risk for a in analyses) / total_analyses if total_analyses > 0 else 0
        last = analyses[0]
        
        return {
            "total_analyses": total_analyses,
            "total_messages": total_messages,
            "avg_risk": round(avg_risk, 2),
            "high_risk_count": last.high_risk_count,
            "medium_risk_count": last.medium_risk_count,
            "low_risk_count": last.low_risk_count,
            "last_analysis_date": last.created_at.isoformat() if last else None,
            "last_analysis_id": last.id if last else None
        }
    
    def get_trend_for_users(self, user_ids: List[int], days: int = 7) -> List[Dict]:
        if not user_ids:
            return []
        
        cutoff_date = datetime.utcnow() - timedelta(days=days)
        
        analyses = self.db.query(Analysis).filter(
            Analysis.user_id.in_(user_ids),
            Analysis.created_at >= cutoff_date
        ).order_by(Analysis.created_at.asc()).all()
        
        return [
            {
                "date": a.created_at.strftime("%Y-%m-%d"),
                "avg_risk": a.avg_risk,
                "total_users": a.total_users,
                "high_risk_count": a.high_risk_count,
                "total_messages": a.total_messages
            }
            for a in analyses
        ]
    
    def get_top_risky_for_users(self, user_ids: List[int], limit: int = 5) -> List[Dict]:
        """Получение топ-сотрудников с высоким риском"""
        if not user_ids:
            return []
        
        # Получаем последний анализ для каждого пользователя
        latest_analyses = []
        for user_id in user_ids:
            analysis = self.db.query(Analysis).filter(
                Analysis.user_id == user_id
            ).order_by(Analysis.created_at.desc()).first()
            if analysis:
                latest_analyses.append(analysis)
        
        results = []
        for a in latest_analyses:
            if a.result_json and a.result_json.get("results"):
                for r in a.result_json.get("results", []):
                    results.append({
                        "user_id": r.get("user_id", "Unknown"),
                        "risk_score": r.get("risk_score", 0),
                        "level": r.get("level", "unknown"),
                        "total_messages": r.get("total_messages", 0)
                    })
        
        sorted_results = sorted(results, key=lambda x: x.get("risk_score", 0), reverse=True)
        return sorted_results[:limit]
    
    def get_history_for_users(self, user_ids: List[int], limit: int = 10) -> List[Dict]:
        if not user_ids:
            return []
        
        analyses = self.db.query(Analysis).filter(
            Analysis.user_id.in_(user_ids)
        ).order_by(Analysis.created_at.desc()).limit(limit).all()
        
        return [
            {
                "id": a.id,
                "date": a.created_at.strftime("%Y-%m-%d %H:%M"),
                "avg_risk": a.avg_risk,
                "total_users": a.total_users,
                "total_messages": a.total_messages,
                "high_risk_count": a.high_risk_count
            }
            for a in analyses
        ]
    
    def get_all_users(self) -> List[Dict]:
        users = self.db.query(User).filter(User.is_active == True).all()
        return [
            {
                "id": u.id,
                "username": u.username,
                "email": u.email,
                "role": u.role,
                "is_active": u.is_active,
                "created_at": u.created_at.isoformat()
            }
            for u in users
        ]
    
    def update_user_role(self, user_id: int, role: str) -> Dict:
        user = self.db.query(User).filter(User.id == user_id).first()
        if not user:
            raise ValueError("Пользователь не найден")
        
        user.role = role
        self.db.commit()
        self.db.refresh(user)
        
        return {
            "id": user.id,
            "username": user.username,
            "role": user.role
        }
    
    def delete_user(self, user_id: int) -> Dict:
        user = self.db.query(User).filter(User.id == user_id).first()
        if not user:
            raise ValueError("Пользователь не найден")
        
        user.is_active = False
        self.db.commit()
        
        return {"id": user_id, "status": "deactivated"}
