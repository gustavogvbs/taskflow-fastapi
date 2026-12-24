from src.controllers.auth.sign_in_controller import SingInController
from src.drivers.jwt_handler import JwtHandler
from src.drivers.password_handler import PasswordHandler
from src.errors.error_handler import handle_errors
from src.models.repositories.users_repository import UsersRepository
from src.views.auth.sign_in_view import SignInView


def sign_in_composer():
    try:
        password_handler = PasswordHandler()
        jwt_handler = JwtHandler()

        model = UsersRepository()
        controller = SingInController(
            users_repository=model, jwt_handler=jwt_handler, password_handler=password_handler
        )
        view = SignInView(controller)

        return view
    except Exception as exception:
        handle_errors(exception)
        raise
