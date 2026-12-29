from src.controllers.auth.sign_in_controller import SignInController
from src.drivers.jwt_handler import JwtHandler
from src.drivers.password_handler import PasswordHandler
from src.models.repositories.users_repository import UsersRepository
from src.views.auth.sign_in_view import SignInView


def sign_in_composer():
    password_handler = PasswordHandler()
    jwt_handler = JwtHandler()

    model = UsersRepository()
    controller = SignInController(
        users_repository=model, jwt_handler=jwt_handler, password_handler=password_handler
    )
    view = SignInView(controller)

    return view
