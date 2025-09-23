from fastapi import FastAPI
from src.infrastructure.adapters.api import routers

app = FastAPI()

app.include_router(routers.router)
