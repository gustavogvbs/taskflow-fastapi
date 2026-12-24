from src.core.env import env
from src.drivers.cookie_handler import CookieHandler
from src.drivers.interface.cookie_handler_interface import ICookieHandler


def make_cookie_handler() -> ICookieHandler:
    environment = env.APP_ENV
    return CookieHandler(secure=environment not in ("development", "testing"))


cookie_handler = make_cookie_handler()
