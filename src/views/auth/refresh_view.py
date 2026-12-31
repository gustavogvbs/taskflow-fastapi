from src.controllers.auth.interface.refresh_controller_interface import IRefreshController

from ..http_types.http_types import HttpRequest, HttpResponse
from ..interface.view_interface import ViewInterface
from .auth_cookies import auth_cookies


class RefreshView(ViewInterface):
    def __init__(self, controller: IRefreshController):
        self.__controller = controller

    async def handle(self, request: HttpResponse) -> HttpRequest:
        tokens = await self.__controller.execute(refresh_token=request["refresh_token"])

        return HttpResponse(status_code=204, body=None, cookies=auth_cookies(tokens=tokens))
