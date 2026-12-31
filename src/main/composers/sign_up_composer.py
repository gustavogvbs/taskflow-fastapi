from src.controllers.auth.sign_up_controller import SignUpController
from src.controllers.auth.token_issuer import TokenIssuer
from src.drivers.jwt_handler import JwtHandler
from src.drivers.password_handler import PasswordHandler
from src.models.repositories.refresh_tokens_repository import RefreshTokensRepository
from src.models.repositories.users_repository import UsersRepository
from src.views.auth.sign_up_view import SignUpView


def sign_up_composer():
    password_handler = PasswordHandler()
    token_issuer = TokenIssuer(JwtHandler(), RefreshTokensRepository())

    model = UsersRepository()
    controller = SignUpController(
        users_repository=model, token_issuer=token_issuer, password_handler=password_handler
    )
    view = SignUpView(controller)

    return view
