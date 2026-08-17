"""
AI-чат для сотрудников
"""

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from datetime import datetime
from sqlalchemy.orm import Session
from typing import Optional

from app.core.analyzer import BurnoutAnalyzer
from app.database import get_db
from app.models_db import User, ChatMessage
from app.security import get_current_user
from app.api.dependencies import require_authenticated

router = APIRouter()
analyzer = BurnoutAnalyzer()

class ChatRequest(BaseModel):
    message: str

class ChatResponse(BaseModel):
    success: bool
    response_text: str
    analysis: Optional[dict] = None
    timestamp: str

def generate_response(analysis: dict) -> str:
    """Генерация дружественного ответа на основе анализа"""
    risk_score = analysis.get('risk_score', 0)
    level = analysis.get('level', 'low')
    recommendations = analysis.get('recommendations', [])
    
    # Приветствие в зависимости от времени
    hour = datetime.now().hour
    if 6 <= hour < 12:
        greeting = "🌅 Доброе утро!"
    elif 12 <= hour < 18:
        greeting = "☀️ Добрый день!"
    else:
        greeting = "🌙 Добрый вечер!"
    
    # Настроение
    if level == 'high':
        mood = "🔴 Я вижу, что вы испытываете сильный стресс."
        advice = "Вам нужен отдых. Пожалуйста, обратите внимание на свое состояние."
    elif level == 'medium':
        mood = "🟡 Уровень стресса повышен. Вы устали."
        advice = "Рекомендую сделать перерыв и отдохнуть."
    else:
        mood = "🟢 Отличное настроение! Вы справляетесь!"
        advice = "Продолжайте в том же духе!"
    
    response = f"""{greeting}

{mood}

📊 *Анализ состояния:*
• Риск: {risk_score * 100:.0f}%
• Уровень: {level}

💡 *Советы:*
"""
    
    for rec in recommendations[:3]:
        response += f"• {rec}\n"
    
    response += f"\n{advice}\n\n💬 Если хотите поговорить подробнее, просто напишите!"
    
    return response

@router.post("/chat", response_model=ChatResponse)
async def chat(
    request: ChatRequest,
    current_user: User = Depends(require_authenticated),
    db: Session = Depends(get_db)
):
    """
    Обработка сообщения от сотрудника с AI-анализом
    """
    try:
        # 1. Анализируем сообщение
        messages = [
            {
                "user_id": current_user.username,
                "text": request.message,
                "timestamp": datetime.now().isoformat()
            }
        ]
        
        results = analyzer.analyze_users(messages)
        
        if not results:
            return ChatResponse(
                success=False,
                response_text="Извините, не удалось проанализировать сообщение. Попробуйте переформулировать.",
                timestamp=datetime.now().isoformat()
            )
        
        analysis = results[0]
        
        # 2. Генерируем ответ
        response_text = generate_response(analysis)
        
        # 3. Сохраняем в БД
        chat_message = ChatMessage(
            user_id=current_user.id,
            text=request.message,
            risk_score=analysis.get('risk_score', 0),
            level=analysis.get('level', 'unknown')
        )
        db.add(chat_message)
        db.commit()
        
        return ChatResponse(
            success=True,
            response_text=response_text,
            analysis=analysis,
            timestamp=datetime.now().isoformat()
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/chat/history")
async def get_chat_history(
    limit: int = 20,
    current_user: User = Depends(require_authenticated),
    db: Session = Depends(get_db)
):
    """
    Получение истории чата пользователя
    """
    messages = db.query(ChatMessage).filter(
        ChatMessage.user_id == current_user.id
    ).order_by(ChatMessage.created_at.desc()).limit(limit).all()
    
    return {
        "success": True,
        "data": [
            {
                "id": m.id,
                "text": m.text,
                "risk_score": m.risk_score,
                "level": m.level,
                "created_at": m.created_at.isoformat()
            }
            for m in messages
        ]
    }
