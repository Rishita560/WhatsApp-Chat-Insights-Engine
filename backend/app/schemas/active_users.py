from pydantic import BaseModel
from typing import List


class ActiveUsersResponse(BaseModel):
    users: List[str]
    message_counts: List[int]