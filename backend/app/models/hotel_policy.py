from sqlalchemy import Column, Integer, String, Text, ForeignKey
from sqlalchemy.orm import relationship
from app.models.base import Base


class HotelPolicy(Base):
    __tablename__ = "hotel_policies"

    id = Column(Integer, primary_key=True, index=True)
    hotel_id = Column(Integer, ForeignKey("hotels.id"), nullable=False)
    policy_type = Column(String(100), nullable=False)
    policy_text = Column(Text, nullable=False)

    hotel = relationship("Hotel", back_populates="policies")
