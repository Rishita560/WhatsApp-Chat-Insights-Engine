import os
from typing import List

from fastapi import APIRouter, Depends, UploadFile, File
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.dependencies import get_current_user
from app.models.user import User

from app.schemas.chat import ChatResponse
from app.schemas.analytics import StatsResponse
from app.schemas.chat_list import ChatListResponse
from app.schemas.timeline import TimelineResponse
from app.schemas.daily_timeline import DailyTimelineResponse
from app.schemas.activity import ActivityResponse
from app.schemas.monthly_activity import MonthlyActivityResponse
from app.schemas.activity_heatmap import ActivityHeatmapResponse
from app.schemas.active_users import ActiveUsersResponse
from app.schemas.emoji_analysis import EmojiAnalysisResponse
from app.schemas.common_words import CommonWordsResponse
from app.schemas.wordcloud import WordCloudResponse

from app.services.chat_service import (
    upload_chat,
    save_messages,
)
from app.services.chat_service import get_chat_dataframe
from app.services.helper import fetch_stats
from app.services.chat_service import get_user_chats
from app.services.chat_service import delete_chat
from app.services.chat_service import get_monthly_timeline
from app.services.chat_service import get_daily_timeline
from app.services.preprocessor import preprocess
from app.services.chat_service import get_week_activity
from app.services.chat_service import get_month_activity
from app.services.chat_service import get_activity_heatmap
from app.services.chat_service import get_most_active_users
from app.services.chat_service import get_emoji_analysis
from app.services.chat_service import get_common_words
from app.services.chat_service import get_wordcloud

router = APIRouter(
    prefix="/api/v1/chats",
    tags=["Chats"]
)


@router.post(
    "/upload",
    response_model=ChatResponse
)
def upload_chat_file(
    file: UploadFile = File(...),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    chat = upload_chat(
        db=db,
        user_id=current_user.id,
        chat_name=os.path.splitext(file.filename)[0],
        file_name=file.filename,
    )

    contents = file.file.read().decode("utf-8")

    df = preprocess(contents)

    save_messages(
    db=db,
    chat_id=chat.id,
    df=df
)

    return chat

@router.get(
    "/{chat_id}/stats",
    response_model=StatsResponse
)
def get_chat_stats(
    chat_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    df = get_chat_dataframe(
        db=db,
        chat_id=chat_id
    )

    total_messages, words, media, links = fetch_stats(
        "Overall",
        df
    )

    return {
        "total_messages": total_messages,
        "total_words": words,
        "media_shared": media,
        "links_shared": links,
    }

@router.get(
    "/{chat_id}/timeline",
    response_model=TimelineResponse
)
def monthly_chat_timeline(
    chat_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return get_monthly_timeline(
        chat_id=chat_id,
        db=db
    )
    
@router.get(
    "/{chat_id}/daily-timeline",
    response_model=DailyTimelineResponse,
    summary="Daily Chat Timeline"
)
def daily_chat_timeline(
    chat_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return get_daily_timeline(
        chat_id=chat_id,
        db=db
    )
    
@router.get(
    "/{chat_id}/weekly-activity",
    response_model=ActivityResponse,
    summary="Weekly Activity"
)
def weekly_activity(
    chat_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return get_week_activity(
        chat_id=chat_id,
        db=db
    )

@router.get(
    "/{chat_id}/monthly-activity",
    response_model=MonthlyActivityResponse,
    summary="Monthly Activity"
)
def monthly_activity(
    chat_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return get_month_activity(
        chat_id=chat_id,
        db=db
    )
    
@router.get(
    "/{chat_id}/activity-heatmap",
    response_model=ActivityHeatmapResponse,
    summary="Activity Heatmap"
)
def activity_heatmap_endpoint(
    chat_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return get_activity_heatmap(
        chat_id=chat_id,
        db=db
    )
    
@router.get(
    "/{chat_id}/active-users",
    response_model=ActiveUsersResponse,
    summary="Most Active Users"
)
def active_users(
    chat_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return get_most_active_users(
        chat_id=chat_id,
        db=db
    )
   
@router.get(
    "/{chat_id}/emoji-analysis",
    response_model=EmojiAnalysisResponse,
    summary="Emoji Analysis"
)
def emoji_analysis_endpoint(
    chat_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return get_emoji_analysis(
        chat_id=chat_id,
        db=db
    )   

@router.get(
    "/{chat_id}/common-words",
    response_model=CommonWordsResponse,
    summary="Most Common Words"
)
def common_words_endpoint(
    chat_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return get_common_words(
        chat_id=chat_id,
        db=db
    )
    
@router.get(
    "/{chat_id}/wordcloud",
    response_model=WordCloudResponse,
    summary="Word Cloud Data"
)
def wordcloud_endpoint(
    chat_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return get_wordcloud(
        chat_id=chat_id,
        db=db
    )
        
@router.get(
    "",
    response_model=List[ChatListResponse]
)
def get_my_chats(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    chats = get_user_chats(
        db=db,
        user_id=current_user.id
    )

    return chats

@router.delete("/{chat_id}")
def remove_chat(
    chat_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    delete_chat(
        db=db,
        chat_id=chat_id,
        user_id=current_user.id
    )

    return {
        "message": "Chat deleted successfully."
    }