# src/errors/types/http_error.py
class HttpError(Exception):
    status_code = 500
    name = "ServerError"

    def __init__(self, message: str) -> None:
        super().__init__(message)
        self.message = message
