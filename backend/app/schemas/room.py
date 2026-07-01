from datetime import datetime
from pydantic import BaseModel
from typing import Optional


class RoomBase(BaseModel):
    room_type: str
    description: Optional[str] = None
    bed_type: Optional[str] = None
    room_capacity: int
    base_price: float
    total_rooms: int
    available_rooms: int
    is_active: Optional[bool] = True


class RoomCreate(RoomBase):
    pass


class RoomUpdate(BaseModel):
    room_type: Optional[str] = None
    description: Optional[str] = None
    bed_type: Optional[str] = None
    room_capacity: Optional[int] = None
    base_price: Optional[float] = None
    total_rooms: Optional[int] = None
    available_rooms: Optional[int] = None
    is_active: Optional[bool] = None


class RoomRead(RoomBase):
    id: int
    hotel_id: int
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}
