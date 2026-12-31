from fastapi import APIRouter, Cookie
from fastapi.responses import JSONResponse, Response

from src.errors.types.http_unauthorized import HttpUnauthorizedError
from src.main.composers.cookie_handler_composer import cookie_handler
from src.main.composers.refresh_composer import refresh_composer
from src.main.composers.sign_in_composer import sign_in_composer
from src.main.composers.sign_out_composer import sign_out_composer
from src.main.composers.sign_up_composer import sign_up_composer
from src.main.dependencies.auth import CurrentUserId
from src.models.repositories.users_repository import UsersRepository
from src.schemas.create_user_schema import CreateUserSchema
from src.schemas.sign_in_schema import SignInSchema
from src.views.http_types.http_types import HttpRequest

auth_routes = APIRouter(tags=["Auth"], prefix="/auth")


@auth_routes.post("/sign-up")
async def sign_up(body: CreateUserSchema):
    http_request = HttpRequest(body=body.model_dump())

    view = sign_up_composer()
    http_response = await view.handle(request=http_request)

    response = JSONResponse(
        content=http_response.body,
        status_code=http_response.status_code,
    )

    for cookie in http_response.cookies:
        cookie_handler.set_cookie(response, cookie.key, cookie.value, cookie.max_age, cookie.path)

    return response


@auth_routes.post("/sign-in")
async def sign_in(body: SignInSchema):
    http_request = HttpRequest(body=body.model_dump())

    view = sign_in_composer()
    http_response = await view.handle(request=http_request)

    response = Response(
        status_code=http_response.status_code,
    )

    for cookie in http_response.cookies:
        cookie_handler.set_cookie(response, cookie.key, cookie.value, cookie.max_age, cookie.path)

    return response


@auth_routes.post("/sign-out", status_code=204)
async def sign_out(refresh_token: str | None = Cookie(default=None)):
    http_request = HttpRequest(body={"refresh_token": refresh_token})
    view = sign_out_composer()

    http_response = await view.handle(request=http_request)

    response = Response(status_code=http_response.status_code)
    cookie_handler.delete_cookie(response, "access_token")
    cookie_handler.delete_cookie(response, "refresh_token", path="/auth")

    return response


@auth_routes.post("/refresh", status_code=204)
async def refresh(refresh_token: str | None = Cookie(default=None)):
    http_request = HttpRequest(body={"refresh_token": refresh_token})
    view = refresh_composer()

    http_response = await view.handle(request=http_request)

    response = Response(status_code=http_response.status_code)
    for cookie in http_response.cookies:
        cookie_handler.set_cookie(response, cookie.key, cookie.value, cookie.max_age, cookie.path)

    return response


@auth_routes.get("/me")
async def me(user_id: CurrentUserId):
    user = await UsersRepository().get_user_by_id(user_id)
    if not user:
        raise HttpUnauthorizedError("Not authenticated")

    return {"id": str(user.id), "name": user.name, "email": user.email}
