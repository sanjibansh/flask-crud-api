from datetime import datetime
from pydantic import BaseModel, EmailStr

from app.models.users import UserRole


class UserSchema(BaseModel):
    id: int | None = None
    username: str
    email: EmailStr
    is_active: bool = True
    role: str = UserRole.USER.value

    class Config:
        orm_mode = True


class UserResponseSchema(BaseModel):
    id: int
    username: str
    email: EmailStr
    is_active: bool
    role: str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
