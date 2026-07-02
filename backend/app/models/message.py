from sqlalchemy import Column, DateTime, ForeignKey, Integer, Text
from sqlalchemy.orm import relationship

from app.database.database import Base


class Message(Base):
    __tablename__ = "messages"

    id = Column(Integer, primary_key=True, index=True)

    chat_id = Column(
        Integer,
        ForeignKey("chats.id", ondelete="CASCADE"),
        nullable=False
    )

    sender = Column(Text, nullable=False)

    message = Column(Text, nullable=False)

    message_type = Column(Text, default="text")

    message_datetime = Column(DateTime, nullable=False)

    chat = relationship(
        "Chat",
        back_populates="messages"
    )