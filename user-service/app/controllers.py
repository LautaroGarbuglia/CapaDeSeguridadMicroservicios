from sqlalchemy.orm import Session
from fastapi import HTTPException

from .database import SessionLocal
from .models import User
from .schemas import UserCreate


def create_user(user: UserCreate) -> User:
    db: Session = SessionLocal()
    try:
        new_user = User(
            name=user.name,
            email=user.email,
            password=user.password
        )

        db.add(new_user)
        db.commit()
        db.refresh(new_user)

        return new_user
    finally:
        db.close()


def get_users() -> list[User]:
    db: Session = SessionLocal()
    try:
        return db.query(User).all()
    finally:
        db.close()


def get_user(user_id: int) -> User:
    db: Session = SessionLocal()
    try:
        user = db.query(User).filter(User.id == user_id).first()
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        return user
    finally:
        db.close()
