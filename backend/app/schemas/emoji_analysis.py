from pydantic import BaseModel
from typing import List


class EmojiAnalysisResponse(BaseModel):
    emojis: List[str]
    counts: List[int]