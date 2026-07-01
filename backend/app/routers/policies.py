from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.auth import get_db, require_roles
from app.schemas.policy import PolicyCreate, PolicyRead
from app import models

router = APIRouter()


@router.post("/hotels/{hotel_id}/policies", response_model=PolicyRead)
def create_policy(hotel_id: int, policy_in: PolicyCreate, db: Session = Depends(get_db), current_user: models.User = Depends(require_roles(["hotel_owner", "admin"]))):
    hotel = db.query(models.Hotel).filter(models.Hotel.id == hotel_id).first()
    if not hotel:
        raise HTTPException(status_code=404, detail="Hotel not found")
    if current_user.role != "admin" and hotel.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not allowed to add policies for this hotel")
    policy = models.HotelPolicy(hotel_id=hotel_id, **policy_in.dict())
    db.add(policy)
    db.commit()
    db.refresh(policy)
    return policy


@router.get("/hotels/{hotel_id}/policies", response_model=List[PolicyRead])
def list_policies(hotel_id: int, db: Session = Depends(get_db)):
    return db.query(models.HotelPolicy).filter(models.HotelPolicy.hotel_id == hotel_id).all()
