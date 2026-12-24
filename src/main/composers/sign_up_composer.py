from src.controllers.auth.sign_up_controller import SingUpController
from src.drivers.jwt_handler import JwtHandler
from src.drivers.password_handler import PasswordHandler
from src.errors.error_handler import handle_errors
from src.models.repositories.users_repository import UsersRepository
from src.views.auth.sign_up_view import SignUpView


def sign_up_composer():
    try:
        password_handler = PasswordHandler()
        jwt_handler = JwtHandler()

        model = UsersRepository()
        controller = SingUpController(
            users_repository=model, jwt_handler=jwt_handler, password_handler=password_handler
        )
        view = SignUpView(controller)

        return view
    except Exception as exception:
        handle_errors(exception)
        raise
