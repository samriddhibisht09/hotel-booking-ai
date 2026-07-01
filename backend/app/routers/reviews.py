from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.auth import get_db, require_roles
from app.schemas.review import ReviewCreate, ReviewRead
from app import models

router = APIRouter()


@router.post("/hotels/{hotel_id}/reviews", response_model=ReviewRead)
def create_review(hotel_id: int, review_in: ReviewCreate, db: Session = Depends(get_db), current_user: models.User = Depends(require_roles(["customer", "hotel_owner", "admin"]))):
    booking = db.query(models.Booking).filter(models.Booking.id == review_in.booking_id, models.Booking.user_id == current_user.id, models.Booking.hotel_id == hotel_id).first()
    if not booking:
        raise HTTPException(status_code=400, detail="You must have a booking for this hotel to leave a review")
    existing_review = db.query(models.Review).filter(models.Review.booking_id == review_in.booking_id).first()
    if existing_review:
        raise HTTPException(status_code=400, detail="Review already exists for this booking")
    review = models.Review(
        user_id=current_user.id,
        hotel_id=hotel_id,
        booking_id=review_in.booking_id,
        rating=review_in.rating,
        title=review_in.title,
        comment=review_in.comment,
    )
    db.add(review)
    db.commit()
    db.refresh(review)
    return review


@router.get("/hotels/{hotel_id}/reviews", response_model=List[ReviewRead])
def list_reviews(hotel_id: int, db: Session = Depends(get_db)):
    return db.query(models.Review).filter(models.Review.hotel_id == hotel_id).all()
