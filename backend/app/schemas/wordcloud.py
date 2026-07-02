from pydantic import BaseModel
from typing import Dict


class WordCloudResponse(BaseModel):
    frequencies: Dict[str, int]