from .http_error import HttpError


class HttpBadRequestError(HttpError):
    def __init__(self, message: str):
        super().__init__(message)
        self.status_code = 400
        self.name = "BadRequest"
        self.message = message
