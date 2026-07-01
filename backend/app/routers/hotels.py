from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.auth import get_db, require_roles, get_current_active_user
from app.schemas.hotel import HotelCreate, HotelRead, HotelUpdate
from app import models

router = APIRouter()


@router.post("/", response_model=HotelRead)
def create_hotel(hotel_in: HotelCreate, db: Session = Depends(get_db), current_user: models.User = Depends(require_roles(["hotel_owner", "admin"]))):
    hotel = models.Hotel(owner_id=current_user.id, **hotel_in.dict())
    db.add(hotel)
    db.commit()
    db.refresh(hotel)
    return hotel


@router.get("/", response_model=List[HotelRead])
def list_hotels(db: Session = Depends(get_db)):
    return db.query(models.Hotel).filter(models.Hotel.is_active == True).all()


@router.get("/{hotel_id}", response_model=HotelRead)
def get_hotel(hotel_id: int, db: Session = Depends(get_db)):
    hotel = db.query(models.Hotel).filter(models.Hotel.id == hotel_id, models.Hotel.is_active == True).first()
    if not hotel:
        raise HTTPException(status_code=404, detail="Hotel not found")
    return hotel


@router.put("/{hotel_id}", response_model=HotelRead)
def update_hotel(hotel_id: int, hotel_in: HotelUpdate, db: Session = Depends(get_db), current_user: models.User = Depends(require_roles(["hotel_owner", "admin"]))):
    hotel = db.query(models.Hotel).filter(models.Hotel.id == hotel_id).first()
    if not hotel:
        raise HTTPException(status_code=404, detail="Hotel not found")
    if current_user.role != "admin" and hotel.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not allowed to update this hotel")
    for field, value in hotel_in.dict(exclude_unset=True).items():
        setattr(hotel, field, value)
    db.commit()
    db.refresh(hotel)
    return hotel


@router.delete("/{hotel_id}")
def delete_hotel(hotel_id: int, db: Session = Depends(get_db), current_user: models.User = Depends(require_roles(["hotel_owner", "admin"]))):
    hotel = db.query(models.Hotel).filter(models.Hotel.id == hotel_id).first()
    if not hotel:
        raise HTTPException(status_code=404, detail="Hotel not found")
    if current_user.role != "admin" and hotel.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not allowed to delete this hotel")
    hotel.is_active = False
    db.commit()
    return {"detail": "Hotel deactivated"}
