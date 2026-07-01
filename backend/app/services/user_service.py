from sqlalchemy.orm import Session
from app import models
from typing import Optional


def get_user(db: Session, user_id: int) -> Optional[models.User]:
    return db.query(models.User).filter(models.User.id == user_id).first()


def get_user_by_email(db: Session, email: str) -> Optional[models.User]:
    return db.query(models.User).filter(models.User.email == email).first()


def create_user(db: Session, user_data: dict) -> models.User:
    user = models.User(**user_data)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user
