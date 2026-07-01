from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.auth import get_db, require_roles
from app.schemas.coupon import CouponCreate, CouponRead
from app import models

router = APIRouter()


@router.post("/", response_model=CouponRead)
def create_coupon(coupon_in: CouponCreate, db: Session = Depends(get_db), current_user: models.User = Depends(require_roles(["admin"]))):
    coupon = models.Coupon(**coupon_in.dict())
    db.add(coupon)
    db.commit()
    db.refresh(coupon)
    return coupon


@router.get("/", response_model=List[CouponRead])
def list_coupons(db: Session = Depends(get_db)):
    return db.query(models.Coupon).all()


@router.get("/{code}", response_model=CouponRead)
def get_coupon(code: str, db: Session = Depends(get_db)):
    coupon = db.query(models.Coupon).filter(models.Coupon.code == code, models.Coupon.is_active == True).first()
    if not coupon:
        raise HTTPException(status_code=404, detail="Coupon not found")
    return coupon
