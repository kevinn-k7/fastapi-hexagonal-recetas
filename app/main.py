from fastapi import FastAPI
from app.adapters.inbound.recipe_controller import router

app = FastAPI()

app.include_router(router)


