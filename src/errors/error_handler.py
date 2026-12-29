from fastapi import Request
from fastapi.responses import JSONResponse

from .types.http_error import HttpError


async def handle_errors(request: Request, error: HttpError) -> JSONResponse:
    return JSONResponse(
        status_code=error.status_code,
        content={"errors": [{"title": error.name, "detail": error.message}]},
    )
