from sqlalchemy.orm import Session
from app.models_db import Analysis
from typing import List, Dict, Optional

def save_analysis(
    db: Session,
    user_id: int,
    results: List[Dict],
    stats: dict
) -> Analysis:
    analysis = Analysis(
        user_id=user_id,
        result_json={
            "results": results,
            "stats": stats
        },
        total_messages=stats.get("total_messages", 0),
        total_users=stats.get("total_users", 0),
        avg_risk=stats.get("avg_risk", 0.0),
        high_risk_count=stats.get("high_risk_count", 0),
        medium_risk_count=stats.get("medium_risk_count", 0),
        low_risk_count=stats.get("low_risk_count", 0)
    )
    db.add(analysis)
    db.commit()
    db.refresh(analysis)
    return analysis

def get_user_analyses(
    db: Session,
    user_id: int,
    limit: int = 10,
    skip: int = 0
) -> List[Analysis]:
    return db.query(Analysis)\
        .filter(Analysis.user_id == user_id)\
        .order_by(Analysis.created_at.desc())\
        .offset(skip)\
        .limit(limit)\
        .all()

def get_latest_analysis(db: Session, user_id: int) -> Optional[Analysis]:
    return db.query(Analysis)\
        .filter(Analysis.user_id == user_id)\
        .order_by(Analysis.created_at.desc())\
        .first()
