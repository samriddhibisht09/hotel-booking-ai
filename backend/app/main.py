from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.exc import OperationalError
from app.database import engine
from app.models import base
from app.routers import auth, hotels, rooms, amenities, bookings, reviews, coupons, policies, search

app = FastAPI(
    title="Hotel Booking AI Backend",
    description="FastAPI backend for hotel booking, authentication, bookings, reviews, coupons and hotel management.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
def startup():
    try:
        base.Base.metadata.create_all(bind=engine)
    except OperationalError:
        # Database may not be available during import. Startup will continue,
        # but database operations will fail until the connection is fixed.
        pass

app.include_router(auth.router, prefix="/auth", tags=["Auth"])
app.include_router(hotels.router, prefix="/hotels", tags=["Hotels"])
app.include_router(rooms.router, tags=["Rooms"])
app.include_router(amenities.router, tags=["Amenities"])
app.include_router(bookings.router, prefix="/bookings", tags=["Bookings"])
app.include_router(reviews.router, tags=["Reviews"])
app.include_router(coupons.router, prefix="/coupons", tags=["Coupons"])
app.include_router(policies.router, tags=["Policies"])
app.include_router(search.router, prefix="/hotels", tags=["Search"])
