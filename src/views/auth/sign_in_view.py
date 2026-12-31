from src.controllers.auth.interface.sign_in_interface import ISignInController

from ..http_types.http_types import HttpRequest, HttpResponse
from ..interface.view_interface import ViewInterface
from .auth_cookies import auth_cookies


class SignInView(ViewInterface):
    def __init__(self, controller: ISignInController):
        self.__controller = controller

    async def handle(self, request: HttpRequest) -> HttpResponse:
        password = request.body["password"]
        email = request.body["email"]

        body_response = await self.__controller.execute(email=email, password=password)
        return HttpResponse(
            status_code=204,
            cookies=auth_cookies(body_response),
        )
