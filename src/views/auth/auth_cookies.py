from src.core.env import env

from ..http_types.http_types import Cookie


def auth_cookies(tokens: dict) -> list[Cookie]:
    return [
        Cookie("access_token", tokens["access_token"], env.JWT_EXPIRE_MINUTES * 60),
        Cookie(
            "refresh_token",
            tokens["refresh_token"],
            env.REFRESH_TOKEN_EXPIRE_DAYS * 86400,
            path="/auth",
        ),
    ]
