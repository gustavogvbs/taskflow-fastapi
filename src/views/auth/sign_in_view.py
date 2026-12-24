from src.controllers.auth.interface.sign_in_interface import ISignInController

from ..http_types.http_types import HttpRequest, HttpResponse
from ..interface.view_interface import ViewInterface


class SignInView(ViewInterface):
    def __init__(self, controller: ISignInController):
        self.__controller = controller

    async def handle(self, request: HttpRequest) -> HttpResponse:
        password = request.body["password"]
        email = request.body["email"]

        body_response = await self.__controller.execute(email=email, password=password)
        return HttpResponse(body=body_response, status_code=200)
