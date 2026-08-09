from fastapi import APIRouter, HTTPException
from app.models import AnalysisRequest, AnalysisResponse

router = APIRouter()

@router.post("/analyze", response_model=AnalysisResponse)
async def analyze_messages(request: AnalysisRequest):
    """
    Анализ сообщений
    
    Принимает список сообщений и возвращает базовую статистику.
    В следующих этапах добавим ML анализ.
    """
    try:
        messages = request.messages
        
        # Проверяем, есть ли сообщения
        if not messages:
            return AnalysisResponse(
                success=False,
                message="Нет сообщений для анализа",
                total_messages=0,
                unique_users=0,
                error="Пустой список сообщений"
            )
        
        # Подсчет уникальных пользователей
        unique_users = len(set(msg.user_id for msg in messages))
        
        # Подсчет сообщений по пользователям (для демонстрации)
        user_counts = {}
        for msg in messages:
            user_counts[msg.user_id] = user_counts.get(msg.user_id, 0) + 1
        
        # Формируем ответ
        return AnalysisResponse(
            success=True,
            message=f"Получено {len(messages)} сообщений от {unique_users} пользователей",
            total_messages=len(messages),
            unique_users=unique_users
        )
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Ошибка при анализе: {str(e)}"
        )

@router.get("/analyze/status")
async def analyze_status():
    """Проверка статуса сервиса анализа"""
    return {
        "status": "ready",
        "version": "1.0.0",
        "features": ["базовый анализ"]
    }
