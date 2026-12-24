from fastapi import FastAPI

from src.main.routers.auth_routes import auth_routes

app = FastAPI()


app.include_router(auth_routes)
