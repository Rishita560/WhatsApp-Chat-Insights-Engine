from pydantic import BaseModel


class DailyTimelineResponse(BaseModel):
    dates: list[str]
    messages: list[int]