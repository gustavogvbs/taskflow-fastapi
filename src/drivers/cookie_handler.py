from typing import Literal

from fastapi import Response

from src.drivers.interface.cookie_handler_interface import ICookieHandler


class CookieHandler(ICookieHandler):
    def __init__(
        self, secure: bool = True, samesite: Literal["lax", "strict", "none"] = "lax"
    ) -> None:
        self._options = {
            "httponly": True,
            "secure": secure,
            "samesite": samesite,
            "path": "/",
        }

    def set_cookie(self, response: Response, key: str, value: str, max_age: int) -> None:
        response.set_cookie(key=key, value=value, max_age=max_age, **self._options)

    def delete_cookie(self, response: Response, key: str) -> None:
        response.delete_cookie(key=key, **self._options)
