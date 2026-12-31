from src.controllers.auth.interface.sign_out_interface import ISignOutController

from ..http_types.http_types import HttpRequest, HttpResponse
from ..interface.view_interface import ViewInterface


class SignOutView(ViewInterface):
    def __init__(self, controller: ISignOutController):
        self.__controller = controller

    async def handle(self, request: HttpRequest) -> HttpResponse:
        await self.__controller.execute(request.body["refresh_token"])

        return HttpResponse(status_code=204, body=None)
