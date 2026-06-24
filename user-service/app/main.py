from fastapi import FastAPI
from .database import Base, engine
from .routes import router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="User Service",
    description="Microservicio de usuarios",
    version="1.0"
)

app.include_router(router)