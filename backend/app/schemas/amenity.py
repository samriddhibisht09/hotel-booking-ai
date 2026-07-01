from pydantic import BaseModel
from typing import Optional


class AmenityBase(BaseModel):
    name: str
    category: Optional[str] = None


class AmenityCreate(AmenityBase):
    pass


class AmenityRead(AmenityBase):
    id: int

    model_config = {"from_attributes": True}
