from .http_error import HttpError


class HttpNotFoundError(HttpError):
    def __init__(self, message: str):
        super().__init__(message)
        self.status_code = 404
        self.name = "NotFound"
        self.message = message
