from src.controllers.auth.interface.sign_in_interface import ISignInController
from src.core.env import env

from ..http_types.http_types import Cookie, HttpRequest, HttpResponse
from ..interface.view_interface import ViewInterface


class SignInView(ViewInterface):
    def __init__(self, controller: ISignInController):
        self.__controller = controller

    async def handle(self, request: HttpRequest) -> HttpResponse:
        password = request.body["password"]
        email = request.body["email"]

        body_response = await self.__controller.execute(email=email, password=password)
        return HttpResponse(
            status_code=204,
            cookies=[Cookie("access_token", body_response["access_token"], env.JWT_EXPIRE_MINUTES)],
        )
