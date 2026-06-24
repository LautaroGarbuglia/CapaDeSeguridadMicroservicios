from fastapi import FastAPI
from .database import Base, engine
from .routes import router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Order Service",
    description="Microservicio de pedidos",
    version="1.0"
)

app.include_router(router)