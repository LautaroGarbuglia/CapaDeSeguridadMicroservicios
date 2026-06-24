import os
import time
import hashlib
from typing import Optional

import jwt
from jwt import ExpiredSignatureError, InvalidTokenError

SECRET_KEY = os.getenv("AUTH_SECRET_KEY", "supersecret")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_SECONDS = 3600

users = {}
next_user_id = 1


def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode("utf-8")).hexdigest()


def create_user(name: str, email: str, password: str) -> dict:
    global next_user_id

    if any(user["email"] == email for user in users.values()):
        raise ValueError("User already exists")

    user = {
        "id": next_user_id,
        "name": name,
        "email": email,
        "password_hash": hash_password(password),
    }

    users[next_user_id] = user
    next_user_id += 1
    return user


def authenticate_user(email: str, password: str) -> Optional[dict]:
    password_hash = hash_password(password)
    for user in users.values():
        if user["email"] == email and user["password_hash"] == password_hash:
            return user
    return None


def create_access_token(data: dict) -> str:
    payload = data.copy()
    expire = time.time() + ACCESS_TOKEN_EXPIRE_SECONDS
    payload.update({"exp": expire})
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)


def verify_token(token: str) -> dict:
    try:
        return jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    except ExpiredSignatureError:
        raise ValueError("Token expired")
    except InvalidTokenError:
        raise ValueError("Invalid token")
