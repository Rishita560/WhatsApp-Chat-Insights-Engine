from datetime import datetime
from pydantic import BaseModel


class ChatListResponse(BaseModel):
    id: int
    chat_name: str
    file_name: str
    uploaded_at: datetime

    class Config:
        from_attributes = True