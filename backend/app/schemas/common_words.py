from pydantic import BaseModel
from typing import List


class CommonWordsResponse(BaseModel):
    words: List[str]
    counts: List[int]