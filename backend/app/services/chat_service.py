from sqlalchemy.orm import Session
from app.models.chat import Chat
from app.models.message import Message
from app.services.helper import monthly_timeline
from app.services.preprocessor import preprocess
from app.services.helper import daily_timeline
from app.services.helper import week_activity_map
from app.services.helper import month_activity_map
from app.services.helper import activity_heatmap
from app.services.helper import most_active_users
from app.services.helper import emoji_analysis
from app.services.helper import most_common_words
from app.services.helper import generate_wordcloud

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

    # Recreate derived date columns
    df["only_date"] = df["date"].dt.date
    df["year"] = df["date"].dt.year
    df["month_num"] = df["date"].dt.month
    df["month"] = df["date"].dt.month_name()
    df["day"] = df["date"].dt.day
    df["day_name"] = df["date"].dt.day_name()
    df["hour"] = df["date"].dt.hour
    df["minute"] = df["date"].dt.minute

    period = []

    for hour in df["hour"]:
        if hour == 23:
            period.append("23-00")
        elif hour == 0:
            period.append("00-1")
        else:
            period.append(f"{hour}-{hour+1}")

    df["period"] = period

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

def get_monthly_timeline(
    chat_id: int,
    db: Session,
):
    df = get_chat_dataframe(
        chat_id=chat_id,
        db=db
    )

    timeline = monthly_timeline(
        "Overall",
        df
    )

    return {
        "labels": timeline["time"].tolist(),
        "values": timeline["message"].tolist()
    }
    
def get_daily_timeline(
    chat_id: int,
    db: Session
):

    df = get_chat_dataframe(db, chat_id)

    timeline = daily_timeline(
        "Overall",
        df
    )

    return {
        "dates": timeline["only_date"].astype(str).tolist(),
        "messages": timeline["message"].tolist()
    }
    
def get_week_activity(
    chat_id: int,
    db: Session
):
    df = get_chat_dataframe(
        db=db,
        chat_id=chat_id
    )

    activity = week_activity_map(
        "Overall",
        df
    )

    return {
        "labels": activity.index.tolist(),
        "values": activity.values.tolist()
    }
    
def get_month_activity(
    chat_id: int,
    db: Session
):
    df = get_chat_dataframe(
        db=db,
        chat_id=chat_id
    )

    activity = month_activity_map(
        "Overall",
        df
    )

    return {
        "labels": activity.index.tolist(),
        "values": activity.values.tolist()
    }
    
def get_activity_heatmap(
    chat_id: int,
    db: Session
):
    df = get_chat_dataframe(
        db=db,
        chat_id=chat_id
    )

    heatmap = activity_heatmap(
        "Overall",
        df
    )

    return {
        "days": heatmap.index.tolist(),
        "periods": heatmap.columns.tolist(),
        "values": heatmap.values.tolist()
    }
    
def get_most_active_users(
    chat_id: int,
    db: Session
):
    df = get_chat_dataframe(
        db=db,
        chat_id=chat_id
    )

    activity = most_active_users(df)

    return {
        "users": activity.index.tolist(),
        "message_counts": activity.values.tolist()
    }
    
def get_emoji_analysis(
    chat_id: int,
    db: Session
):
    df = get_chat_dataframe(
        db=db,
        chat_id=chat_id
    )

    emoji_data = emoji_analysis(df)

    return {
        "emojis": [item[0] for item in emoji_data],
        "counts": [item[1] for item in emoji_data]
    }
    
def get_common_words(
    chat_id: int,
    db: Session
):
    df = get_chat_dataframe(
        db=db,
        chat_id=chat_id
    )

    common = most_common_words(df)

    return {
        "words": [item[0] for item in common],
        "counts": [item[1] for item in common]
    }
    
def get_wordcloud(
    chat_id: int,
    db: Session
):
    df = get_chat_dataframe(
        db=db,
        chat_id=chat_id
    )

    frequencies = generate_wordcloud(df)

    return {
        "frequencies": frequencies
    }