from datetime import datetime
from sqlalchemy import Column, Integer, String, Float, DateTime, Boolean
from app.models.base import Base


class Coupon(Base):
    __tablename__ = "coupons"

    id = Column(Integer, primary_key=True, index=True)
    code = Column(String(100), nullable=False, unique=True, index=True)
    discount_type = Column(String(50), nullable=False)
    discount_value = Column(Float, nullable=False)
    min_booking_amount = Column(Float, nullable=True)
    max_discount = Column(Float, nullable=True)
    valid_from = Column(DateTime, nullable=False)
    valid_to = Column(DateTime, nullable=False)
    is_active = Column(Boolean, default=True)
