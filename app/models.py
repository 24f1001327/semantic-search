from typing import List
from pydantic import BaseModel

class RankRequest(BaseModel):
    query_id: str
    query: str
    candidates: List[str]