from pydantic import BaseModel
from typing import Optional


class PolicyCreate(BaseModel):
    policy_type: str
    policy_text: str


class PolicyRead(PolicyCreate):
    id: int
    hotel_id: int

    model_config = {"from_attributes": True}
