from sqlalchemy import Column, Integer, ForeignKey
from sqlalchemy.orm import relationship
from app.models.base import Base


class HotelAmenity(Base):
    __tablename__ = "hotel_amenities"

    id = Column(Integer, primary_key=True, index=True)
    hotel_id = Column(Integer, ForeignKey("hotels.id"), nullable=False)
    amenity_id = Column(Integer, ForeignKey("amenities.id"), nullable=False)

    hotel = relationship("Hotel", back_populates="amenities")
    amenity = relationship("Amenity", back_populates="hotel_links")
