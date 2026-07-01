from datetime import date, datetime
from pydantic import BaseModel
from typing import Optional


class BookingBase(BaseModel):
    hotel_id: int
    room_id: int
    check_in_date: date
    check_out_date: date
    number_of_rooms: int
    number_of_guests: int


class BookingCreate(BookingBase):
    pass


class BookingRead(BaseModel):
    id: int
    user_id: int
    hotel_id: int
    room_id: int
    check_in_date: date
    check_out_date: date
    number_of_rooms: int
    number_of_guests: int
    total_price: float
    booking_status: str
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}
