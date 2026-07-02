from pydantic import BaseModel
from typing import List


class MonthlyActivityResponse(BaseModel):
    labels: List[str]
    values: List[int]