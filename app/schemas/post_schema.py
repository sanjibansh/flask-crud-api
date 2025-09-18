from pydantic import BaseModel
from datetime import datetime
from datetime import date


class PostCreateSchema(BaseModel):
    title: str
    content: str
    user_id: int | None = None

    # class Config:
    #     orm_mode = True


class PostResponseSchema(BaseModel):
    id: int
    title: str
    content: str
    created_at: datetime
    updated_at: datetime
    user_id: int

    class Config:
        from_attributes = True
        json_encoders = {
            datetime: lambda v: v.date().isoformat()  # convert datetime → YYYY-MM-DD
        }
