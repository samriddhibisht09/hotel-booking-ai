from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.auth import get_db, require_roles
from app.schemas.amenity import AmenityCreate, AmenityRead
from app import models

router = APIRouter()


@router.post("/", response_model=AmenityRead)
def create_amenity(amenity_in: AmenityCreate, db: Session = Depends(get_db), current_user: models.User = Depends(require_roles(["admin"]))):
    amenity = models.Amenity(**amenity_in.dict())
    db.add(amenity)
    db.commit()
    db.refresh(amenity)
    return amenity


@router.get("/", response_model=List[AmenityRead])
def list_amenities(db: Session = Depends(get_db)):
    return db.query(models.Amenity).all()


@router.post("/hotels/{hotel_id}/amenities")
def add_amenity_to_hotel(hotel_id: int, amenity_id: int, db: Session = Depends(get_db), current_user: models.User = Depends(require_roles(["hotel_owner", "admin"]))):
    hotel = db.query(models.Hotel).filter(models.Hotel.id == hotel_id).first()
    if not hotel:
        raise HTTPException(status_code=404, detail="Hotel not found")
    if current_user.role != "admin" and hotel.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not allowed to add amenities to this hotel")
    amenity = db.query(models.Amenity).filter(models.Amenity.id == amenity_id).first()
    if not amenity:
        raise HTTPException(status_code=404, detail="Amenity not found")
    link = models.HotelAmenity(hotel_id=hotel_id, amenity_id=amenity_id)
    db.add(link)
    db.commit()
    return {"detail": "Amenity added to hotel"}
