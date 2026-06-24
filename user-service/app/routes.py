from fastapi import APIRouter, Depends
from .auth import verify_token
from .controllers import create_user as create_user_controller, get_users as get_users_controller, get_user as get_user_controller
from .schemas import UserCreate

router = APIRouter(dependencies=[Depends(verify_token)])

@router.post("/users")
def create_user(user: UserCreate):
    return create_user_controller(user)

@router.get("/users")
def get_users():
    return get_users_controller()

@router.get("/users/{user_id}")
def get_user(user_id: int):
    return get_user_controller(user_id)
