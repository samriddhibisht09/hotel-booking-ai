from pydantic import BaseModel
from typing import List, Optional


class HotelSearchParams(BaseModel):
    city: Optional[str] = None
    min_price: Optional[float] = None
    max_price: Optional[float] = None
    star_rating: Optional[int] = None
    average_rating: Optional[float] = None
    hotel_type: Optional[str] = None
    amenities: Optional[List[str]] = None
    guests: Optional[int] = None
    sort_by: Optional[str] = None
