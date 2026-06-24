from sqlalchemy.orm import Session
from fastapi import HTTPException
import requests

from .database import SessionLocal
from .models import Order
from .schemas import OrderCreate

USER_SERVICE_URL = "http://user-service:8000/users"


def create_order(order: OrderCreate, bearer_token: str) -> Order:
    response = requests.get(
        f"{USER_SERVICE_URL}/{order.user_id}",
        headers={"Authorization": f"Bearer {bearer_token}"}
    )
    if response.status_code != 200:
        raise HTTPException(status_code=404, detail="User not found")

    db: Session = SessionLocal()
    try:
        new_order = Order(
            user_id=order.user_id,
            product=order.product,
            quantity=order.quantity,
            status="PENDING"
        )

        db.add(new_order)
        db.commit()
        db.refresh(new_order)

        return new_order
    finally:
        db.close()


def get_orders() -> list[Order]:
    db: Session = SessionLocal()
    try:
        return db.query(Order).all()
    finally:
        db.close()
