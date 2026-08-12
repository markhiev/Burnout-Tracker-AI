from pydantic import BaseModel

class UserCreate(BaseModel):
    username: str
    email: str
    password: str

class UserResponse(BaseModel):
    id: int
    username: str
    email: str
    is_active: bool
    role: str = "employee"  # ← добавляем роль

    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str
