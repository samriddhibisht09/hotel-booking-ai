from datetime import datetime
from pydantic import BaseModel
from typing import Optional


class CouponBase(BaseModel):
    code: str
    discount_type: str
    discount_value: float
    min_booking_amount: Optional[float] = None
    max_discount: Optional[float] = None
    valid_from: datetime
    valid_to: datetime
    is_active: Optional[bool] = True


class CouponCreate(CouponBase):
    pass


class CouponRead(CouponBase):
    id: int

    model_config = {"from_attributes": True}
