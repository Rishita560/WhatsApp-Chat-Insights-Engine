from pydantic import BaseModel


class ActivityResponse(BaseModel):
    labels: list[str]
    values: list[int]