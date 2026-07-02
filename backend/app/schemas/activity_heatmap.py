from pydantic import BaseModel
from typing import List


class ActivityHeatmapResponse(BaseModel):
    days: List[str]
    periods: List[str]
    values: List[List[int]]