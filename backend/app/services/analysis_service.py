from typing import List, Dict, Optional
import numpy as np
from datetime import datetime
from sqlalchemy.orm import Session

from app.core.analyzer import BurnoutAnalyzer
from app.crud import save_analysis, get_user_analyses, get_latest_analysis

class AnalysisService:
    def __init__(self, db: Session = None):
        self.db = db
        self.analyzer = BurnoutAnalyzer()
    
    def analyze_messages(self, messages: List[Dict], user_id: Optional[int] = None) -> Dict:
        if not messages:
            return {
                "success": False,
                "results": [],
                "stats": {
                    "total_users": 0,
                    "avg_risk": 0,
                    "high_risk_count": 0,
                    "medium_risk_count": 0,
                    "low_risk_count": 0,
                    "total_messages": 0
                },
                "error": "Нет сообщений для анализа"
            }
        
        try:
            ml_results = self.analyzer.analyze_users(messages)
            
            results = []
            for r in ml_results:
                results.append({
                    "user_id": r['user_id'],
                    "risk_score": r['risk_score'],
                    "level": r['level'],
                    "color": r['color'],
                    "breakdown": r.get('breakdown', {}),
                    "total_messages": r['total_messages'],
                    "timestamp": r['timestamp'],
                    "recommendations": r.get('recommendations', [])
                })
            
            stats = self._calculate_stats(results)
            
            # ✅ СОХРАНЯЕМ В БД
            if self.db and user_id:
                saved = save_analysis(self.db, user_id, results, stats)
                print(f"✅ Анализ сохранён в БД! ID: {saved.id}")
            
            return {
                "success": True,
                "results": results,
                "stats": stats
            }
            
        except Exception as e:
            return {
                "success": False,
                "results": [],
                "stats": {
                    "total_users": 0,
                    "avg_risk": 0,
                    "high_risk_count": 0,
                    "medium_risk_count": 0,
                    "low_risk_count": 0,
                    "total_messages": 0
                },
                "error": f"Ошибка при анализе: {str(e)}"
            }
    
    def get_history(self, user_id: int, limit: int = 10) -> List[Dict]:
        if not self.db:
            return []
        
        analyses = get_user_analyses(self.db, user_id, limit)
        return [
            {
                "id": a.id,
                "created_at": a.created_at.isoformat(),
                "total_users": a.total_users,
                "total_messages": a.total_messages,
                "avg_risk": a.avg_risk,
                "high_risk_count": a.high_risk_count,
                "medium_risk_count": a.medium_risk_count,
                "low_risk_count": a.low_risk_count
            }
            for a in analyses
        ]
    
    def get_latest(self, user_id: int) -> Optional[Dict]:
        if not self.db:
            return None
        
        analysis = get_latest_analysis(self.db, user_id)
        if not analysis:
            return None
        
        return {
            "id": analysis.id,
            "created_at": analysis.created_at.isoformat(),
            "total_users": analysis.total_users,
            "total_messages": analysis.total_messages,
            "avg_risk": analysis.avg_risk,
            "result_json": analysis.result_json
        }
    
    def _calculate_stats(self, results: List[Dict]) -> Dict:
        if not results:
            return {
                "total_users": 0,
                "avg_risk": 0,
                "high_risk_count": 0,
                "medium_risk_count": 0,
                "low_risk_count": 0,
                "total_messages": 0
            }
        
        total_users = len(results)
        avg_risk = round(np.mean([r['risk_score'] for r in results]), 2)
        high_risk_count = sum(1 for r in results if r['level'] == 'high')
        medium_risk_count = sum(1 for r in results if r['level'] == 'medium')
        low_risk_count = sum(1 for r in results if r['level'] == 'low')
        total_messages = sum(r['total_messages'] for r in results)
        
        return {
            "total_users": total_users,
            "avg_risk": avg_risk,
            "high_risk_count": high_risk_count,
            "medium_risk_count": medium_risk_count,
            "low_risk_count": low_risk_count,
            "total_messages": total_messages
        }
