from datetime import datetime
from pydantic import BaseModel
from typing import Optional


class HotelBase(BaseModel):
    name: str
    description: Optional[str] = None
    address: str
    city: str
    state: str
    pincode: str
    star_rating: Optional[int] = None
    average_rating: Optional[float] = 0.0
    hotel_type: Optional[str] = None
    total_rooms: Optional[int] = 0
    check_in_time: Optional[str] = None
    check_out_time: Optional[str] = None
    is_active: Optional[bool] = True


class HotelCreate(HotelBase):
    pass


class HotelUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    address: Optional[str] = None
    city: Optional[str] = None
    state: Optional[str] = None
    pincode: Optional[str] = None
    star_rating: Optional[int] = None
    average_rating: Optional[float] = None
    hotel_type: Optional[str] = None
    total_rooms: Optional[int] = None
    check_in_time: Optional[str] = None
    check_out_time: Optional[str] = None
    is_active: Optional[bool] = None


class HotelRead(HotelBase):
    id: int
    owner_id: int
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}
