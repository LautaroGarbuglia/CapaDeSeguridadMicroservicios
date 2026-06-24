from fastapi import FastAPI, HTTPException

from .auth import create_user, authenticate_user, create_access_token
from .schemas import CreateUserRequest, LoginRequest, TokenResponse, UserResponse

app = FastAPI(
    title="Auth Service",
    description="Microservicio de autenticación",
    version="1.0"
)


@app.post("/create-user", response_model=UserResponse)
def create_user_endpoint(user: CreateUserRequest):
    try:
        created = create_user(user.name, user.email, user.password)
        return {
            "id": created["id"],
            "name": created["name"],
            "email": created["email"],
        }
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))


@app.post("/login", response_model=TokenResponse)
def login_endpoint(request: LoginRequest):
    user = authenticate_user(request.email, request.password)
    if not user:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = create_access_token({"sub": user["email"], "user_id": user["id"], "name": user["name"]})
    return {"access_token": token, "token_type": "bearer"}
