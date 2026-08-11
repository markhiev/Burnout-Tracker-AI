from sqlalchemy.orm import Session
from sqlalchemy import func
from datetime import datetime, timedelta
from typing import List, Dict
from app.models_db import Analysis
from app.crud import get_user_analyses

class DashboardService:
    def __init__(self, db: Session):
        self.db = db
    
    def get_stats(self, user_id: int) -> Dict:
        total_analyses = self.db.query(Analysis).filter(Analysis.user_id == user_id).count()
        last_analysis = self.db.query(Analysis).filter(Analysis.user_id == user_id).order_by(Analysis.created_at.desc()).first()
        avg_risk = self.db.query(func.avg(Analysis.avg_risk)).filter(Analysis.user_id == user_id).scalar() or 0.0
        
        if last_analysis:
            high_risk = last_analysis.high_risk_count
            medium_risk = last_analysis.medium_risk_count
            low_risk = last_analysis.low_risk_count
        else:
            high_risk = medium_risk = low_risk = 0
        
        total_messages = self.db.query(func.sum(Analysis.total_messages)).filter(Analysis.user_id == user_id).scalar() or 0
        
        return {
            "total_analyses": total_analyses,
            "total_messages": int(total_messages),
            "avg_risk": round(avg_risk, 2),
            "high_risk_count": high_risk,
            "medium_risk_count": medium_risk,
            "low_risk_count": low_risk,
            "last_analysis_date": last_analysis.created_at.isoformat() if last_analysis else None,
            "last_analysis_id": last_analysis.id if last_analysis else None
        }
    
    def get_trend(self, user_id: int, days: int = 7) -> List[Dict]:
        cutoff_date = datetime.utcnow() - timedelta(days=days)
        analyses = self.db.query(Analysis).filter(
            Analysis.user_id == user_id,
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
    
    def get_top_risky(self, user_id: int, limit: int = 5) -> List[Dict]:
        last_analysis = self.db.query(Analysis).filter(Analysis.user_id == user_id).order_by(Analysis.created_at.desc()).first()
        if not last_analysis or not last_analysis.result_json:
            return []
        results = last_analysis.result_json.get("results", [])
        sorted_results = sorted(results, key=lambda x: x.get("risk_score", 0), reverse=True)
        return [
            {
                "user_id": r.get("user_id", "Unknown"),
                "risk_score": r.get("risk_score", 0),
                "level": r.get("level", "unknown"),
                "total_messages": r.get("total_messages", 0)
            }
            for r in sorted_results[:limit]
        ]
    
    def get_history_summary(self, user_id: int, limit: int = 10) -> List[Dict]:
        analyses = get_user_analyses(self.db, user_id, limit)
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
