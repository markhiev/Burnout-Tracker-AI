from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.models_db import User
from app.security import get_current_user
from app.database import get_db

def get_current_user_with_db(
    token: User = Depends(get_current_user),
    db: Session = Depends(get_db)
) -> User:
    return token

# === ПРОВЕРКИ РОЛЕЙ ===

def require_admin(current_user: User = Depends(get_current_user)):
    if current_user.role != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Требуются права администратора"
        )
    return current_user

def require_hr_or_admin(current_user: User = Depends(get_current_user)):
    if current_user.role not in ["admin", "hr"]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Требуются права HR или администратора"
        )
    return current_user

def require_authenticated(current_user: User = Depends(get_current_user)):
    return current_user

# === ПРОВЕРКА ДОСТУПА К ДАННЫМ ===

def get_visible_user_ids(current_user: User, db: Session) -> List[int]:
    """Получает список ID пользователей для текущей роли"""
    
    # ADMIN и HR видят всех активных пользователей
    if current_user.role in ["admin", "hr"]:
        users = db.query(User).filter(User.is_active == True).all()
        return [u.id for u in users]
    
    # MANAGER видит свою команду (по department)
    elif current_user.role == "manager":
        # Если у менеджера указан департамент — видит всех в этом департаменте
        if current_user.department:
            users = db.query(User).filter(
                User.is_active == True,
                User.department == current_user.department
            ).all()
            return [u.id for u in users]
        # Если департамент не указан — видит только себя
        else:
            return [current_user.id]
    
    # EMPLOYEE видит только себя
    else:
        return [current_user.id]
