from pydantic import BaseModel
from typing import List


class TimelineResponse(BaseModel):
    labels: List[str]
    values: List[int]