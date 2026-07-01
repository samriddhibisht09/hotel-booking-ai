from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import List, Optional
from app.auth import get_db
from app import models
from app.schemas.hotel import HotelRead

router = APIRouter()


@router.get("/search", response_model=List[HotelRead])
def search_hotels(
    city: Optional[str] = None,
    min_price: Optional[float] = Query(None, ge=0),
    max_price: Optional[float] = Query(None, ge=0),
    star_rating: Optional[int] = None,
    average_rating: Optional[float] = None,
    hotel_type: Optional[str] = None,
    amenities: Optional[List[str]] = Query(None),
    guests: Optional[int] = None,
    sort_by: Optional[str] = None,
    db: Session = Depends(get_db),
):
    query = db.query(models.Hotel).filter(models.Hotel.is_active == True)

    if city:
        query = query.filter(models.Hotel.city.ilike(f"%{city}%"))
    if star_rating is not None:
        query = query.filter(models.Hotel.star_rating == star_rating)
    if average_rating is not None:
        query = query.filter(models.Hotel.average_rating >= average_rating)
    if hotel_type:
        query = query.filter(models.Hotel.hotel_type.ilike(f"%{hotel_type}%"))
    if guests is not None:
        query = query.join(models.Room).filter(models.Room.room_capacity >= guests, models.Room.is_active == True)
    if amenities:
        query = query.join(models.HotelAmenity).join(models.Amenity).filter(models.Amenity.name.in_(amenities))
    if min_price is not None or max_price is not None:
        query = query.join(models.Room).filter(models.Room.is_active == True)
        if min_price is not None:
            query = query.filter(models.Room.base_price >= min_price)
        if max_price is not None:
            query = query.filter(models.Room.base_price <= max_price)
    if sort_by == "price_low":
        query = query.join(models.Room).order_by(models.Room.base_price.asc())
    elif sort_by == "price_high":
        query = query.join(models.Room).order_by(models.Room.base_price.desc())
    elif sort_by == "rating":
        query = query.order_by(models.Hotel.average_rating.desc())

    return query.distinct().all()
