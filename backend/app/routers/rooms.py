from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.auth import get_db, require_roles
from app.schemas.room import RoomCreate, RoomRead, RoomUpdate
from app import models

router = APIRouter()


@router.post("/hotels/{hotel_id}/rooms", response_model=RoomRead)
def create_room(hotel_id: int, room_in: RoomCreate, db: Session = Depends(get_db), current_user: models.User = Depends(require_roles(["hotel_owner", "admin"]))):
    hotel = db.query(models.Hotel).filter(models.Hotel.id == hotel_id, models.Hotel.is_active == True).first()
    if not hotel:
        raise HTTPException(status_code=404, detail="Hotel not found")
    if current_user.role != "admin" and hotel.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not allowed to add rooms for this hotel")
    room = models.Room(hotel_id=hotel_id, **room_in.dict())
    db.add(room)
    db.commit()
    db.refresh(room)
    return room


@router.get("/hotels/{hotel_id}/rooms", response_model=List[RoomRead])
def list_rooms(hotel_id: int, db: Session = Depends(get_db)):
    hotel = db.query(models.Hotel).filter(models.Hotel.id == hotel_id, models.Hotel.is_active == True).first()
    if not hotel:
        raise HTTPException(status_code=404, detail="Hotel not found")
    return db.query(models.Room).filter(models.Room.hotel_id == hotel_id, models.Room.is_active == True).all()


@router.put("/rooms/{room_id}", response_model=RoomRead)
def update_room(room_id: int, room_in: RoomUpdate, db: Session = Depends(get_db), current_user: models.User = Depends(require_roles(["hotel_owner", "admin"]))):
    room = db.query(models.Room).filter(models.Room.id == room_id).first()
    if not room:
        raise HTTPException(status_code=404, detail="Room not found")
    if current_user.role != "admin" and room.hotel.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not allowed to update this room")
    for field, value in room_in.dict(exclude_unset=True).items():
        setattr(room, field, value)
    db.commit()
    db.refresh(room)
    return room


@router.delete("/rooms/{room_id}")
def delete_room(room_id: int, db: Session = Depends(get_db), current_user: models.User = Depends(require_roles(["hotel_owner", "admin"]))):
    room = db.query(models.Room).filter(models.Room.id == room_id).first()
    if not room:
        raise HTTPException(status_code=404, detail="Room not found")
    if current_user.role != "admin" and room.hotel.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not allowed to delete this room")
    room.is_active = False
    db.commit()
    return {"detail": "Room deactivated"}
