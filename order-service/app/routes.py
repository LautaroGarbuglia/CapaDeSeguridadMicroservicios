from fastapi import APIRouter, Depends
from .auth import verify_token, get_token
from .controllers import create_order as create_order_controller, get_orders as get_orders_controller
from .schemas import OrderCreate

router = APIRouter(dependencies=[Depends(verify_token)])

@router.post("/orders")
def create_order(order: OrderCreate, token: str = Depends(get_token)):
    return create_order_controller(order, token)

@router.get("/orders")
def get_orders():
    return get_orders_controller()
