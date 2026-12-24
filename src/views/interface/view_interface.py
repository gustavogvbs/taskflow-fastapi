from abc import ABC, abstractmethod

from views.http_types.http_types import HttpRequest, HttpResponse


class ViewInterface(ABC):
    @abstractmethod
    async def handle(self, request: HttpRequest) -> HttpResponse:
        pass
