from src.controllers.auth.interface.sign_up_interface import ISignUpController
from views.http_types.http_types import HttpRequest, HttpResponse

from ..interface.view_interface import ViewInterface


class SignUpView(ViewInterface):
    def __init__(self, controller: ISignUpController):
        self.__controller = controller

    async def handle(self, request: HttpRequest) -> HttpResponse:
        user_data = request.body
        body_response = await self.__controller.execute(user_data=user_data)

        return HttpResponse(body=body_response, status_code=201)
