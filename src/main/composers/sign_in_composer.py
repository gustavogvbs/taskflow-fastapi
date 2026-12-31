from src.controllers.auth.sign_in_controller import SignInController
from src.controllers.auth.token_issuer import TokenIssuer
from src.drivers.jwt_handler import JwtHandler
from src.drivers.password_handler import PasswordHandler
from src.models.repositories.refresh_tokens_repository import RefreshTokensRepository
from src.models.repositories.users_repository import UsersRepository
from src.views.auth.sign_in_view import SignInView


def sign_in_composer():
    password_handler = PasswordHandler()
    token_issuer = TokenIssuer(JwtHandler(), RefreshTokensRepository())

    model = UsersRepository()
    controller = SignInController(
        users_repository=model, token_issuer=token_issuer, password_handler=password_handler
    )
    view = SignInView(controller)

    return view
