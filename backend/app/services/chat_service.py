from sqlalchemy.orm import Session
from app.models.chat import Chat
from app.models.message import Message


def upload_chat(
    db: Session,
    user_id: int,
    chat_name: str,
    file_name: str,
):
    chat = Chat(
        user_id=user_id,
        chat_name=chat_name,
        file_name=file_name,
    )

    db.add(chat)
    db.commit()
    db.refresh(chat)

    return chat

def save_messages(
    db: Session,
    chat_id: int,
    df
):
    for _, row in df.iterrows():

        message = Message(
            chat_id=chat_id,
            sender=row["user"],
            message=row["message"],
            message_datetime=row["date"],
            message_type="text"
        )

        db.add(message)

    db.commit()

import pandas as pd


def get_chat_dataframe(
    db: Session,
    chat_id: int
):
    messages = (
        db.query(Message)
        .filter(Message.chat_id == chat_id)
        .all()
    )

    data = []

    for msg in messages:
        data.append({
            "date": msg.message_datetime,
            "user": msg.sender,
            "message": msg.message
        })

    df = pd.DataFrame(data)

    return df


def get_user_chats(
    db: Session,
    user_id: int
):
    chats = (
        db.query(Chat)
        .filter(Chat.user_id == user_id)
        .order_by(Chat.uploaded_at.desc())
        .all()
    )

    return chats

from fastapi import HTTPException


def delete_chat(
    db: Session,
    chat_id: int,
    user_id: int
):
    chat = (
        db.query(Chat)
        .filter(
            Chat.id == chat_id,
            Chat.user_id == user_id
        )
        .first()
    )

    if not chat:
        raise HTTPException(
            status_code=404,
            detail="Chat not found."
        )

    db.delete(chat)
    db.commit()