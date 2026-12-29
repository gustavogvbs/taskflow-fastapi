from fastapi import FastAPI

from src.errors.error_handler import handle_errors
from src.errors.types.http_error import HttpError
from src.main.routers.auth_routes import auth_routes

app = FastAPI()

app.add_exception_handler(HttpError, handle_errors)

app.include_router(auth_routes)
