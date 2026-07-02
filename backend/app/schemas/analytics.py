from pydantic import BaseModel


class StatsResponse(BaseModel):
    total_messages: int
    total_words: int
    media_shared: int
    links_shared: int