from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.auth import get_db, require_roles
from app.schemas.booking import BookingCreate, BookingRead
from app import models

router = APIRouter()


def calculate_total_price(room: models.Room, number_of_rooms: int, nights: int) -> float:
    return room.base_price * number_of_rooms * nights


@router.post("/", response_model=BookingRead)
def create_booking(booking_in: BookingCreate, db: Session = Depends(get_db), current_user: models.User = Depends(require_roles(["customer", "hotel_owner", "admin"]))):
    room = db.query(models.Room).filter(models.Room.id == booking_in.room_id, models.Room.is_active == True).first()
    if not room:
        raise HTTPException(status_code=404, detail="Room not found")
    if room.available_rooms < booking_in.number_of_rooms:
        raise HTTPException(status_code=400, detail="Not enough rooms available")
    if booking_in.number_of_guests > room.room_capacity * booking_in.number_of_rooms:
        raise HTTPException(status_code=400, detail="Guest count exceeds room capacity")
    hotel = db.query(models.Hotel).filter(models.Hotel.id == booking_in.hotel_id).first()
    if not hotel:
        raise HTTPException(status_code=404, detail="Hotel not found")
    nights = (booking_in.check_out_date - booking_in.check_in_date).days
    if nights <= 0:
        raise HTTPException(status_code=400, detail="Check-out date must be after check-in date")
    total_price = calculate_total_price(room, booking_in.number_of_rooms, nights)
    booking = models.Booking(
        user_id=current_user.id,
        hotel_id=booking_in.hotel_id,
        room_id=booking_in.room_id,
        check_in_date=booking_in.check_in_date,
        check_out_date=booking_in.check_out_date,
        number_of_rooms=booking_in.number_of_rooms,
        number_of_guests=booking_in.number_of_guests,
        total_price=total_price,
        booking_status="confirmed",
    )
    room.available_rooms -= booking_in.number_of_rooms
    db.add(booking)
    db.commit()
    db.refresh(booking)
    return booking


@router.get("/my", response_model=List[BookingRead])
def get_my_bookings(db: Session = Depends(get_db), current_user: models.User = Depends(require_roles(["customer", "hotel_owner", "admin"]))):
    return db.query(models.Booking).filter(models.Booking.user_id == current_user.id).all()


@router.get("/{booking_id}", response_model=BookingRead)
def get_booking(booking_id: int, db: Session = Depends(get_db), current_user: models.User = Depends(require_roles(["customer", "hotel_owner", "admin"]))):
    booking = db.query(models.Booking).filter(models.Booking.id == booking_id).first()
    if not booking:
        raise HTTPException(status_code=404, detail="Booking not found")
    if current_user.role != "admin" and booking.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not allowed to view this booking")
    return booking


@router.put("/{booking_id}/cancel")
def cancel_booking(booking_id: int, db: Session = Depends(get_db), current_user: models.User = Depends(require_roles(["customer", "hotel_owner", "admin"]))):
    booking = db.query(models.Booking).filter(models.Booking.id == booking_id).first()
    if not booking:
        raise HTTPException(status_code=404, detail="Booking not found")
    if current_user.role != "admin" and booking.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not allowed to cancel this booking")
    if booking.booking_status == "cancelled":
        raise HTTPException(status_code=400, detail="Booking already cancelled")
    room = db.query(models.Room).filter(models.Room.id == booking.room_id).first()
    if room:
        room.available_rooms += booking.number_of_rooms
    booking.booking_status = "cancelled"
    db.commit()
    return {"detail": "Booking cancelled"}
