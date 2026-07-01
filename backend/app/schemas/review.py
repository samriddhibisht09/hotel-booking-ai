from pydantic import BaseModel
from typing import Optional


class ReviewCreate(BaseModel):
    booking_id: int
    rating: int
    title: Optional[str] = None
    comment: Optional[str] = None


class ReviewRead(BaseModel):
    id: int
    user_id: int
    hotel_id: int
    booking_id: int
    rating: int
    title: Optional[str] = None
    comment: Optional[str] = None
    created_at: datetime

    model_config = {"from_attributes": True}
