from .http_error import HttpError


class HttpUnprocessableEntityError(HttpError):
    def __init__(self, message: str):
        super().__init__(message)
        self.status_code = 422
        self.name = "UnprocessableEntity"
        self.message = message
