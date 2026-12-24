from abc import ABC, abstractmethod

from fastapi import Response


class ICookieHandler(ABC):
    @abstractmethod
    def set_cookie(self, response: Response, key: str, value: str, max_age: int) -> None:
        pass

    @abstractmethod
    def delete_cookie(self, response: Response, key: str) -> None:
        pass
