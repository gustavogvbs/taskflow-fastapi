from src.controllers.auth.refresh_controller import RefreshController
from src.controllers.auth.token_issuer import TokenIssuer
from src.drivers.jwt_handler import JwtHandler
from src.models.repositories.refresh_tokens_repository import RefreshTokensRepository
from src.views.auth.refresh_view import RefreshView


def refresh_composer():
    repository = RefreshTokensRepository()
    token_issuer = TokenIssuer(JwtHandler(), repository)

    controller = RefreshController(repository, token_issuer)
    view = RefreshView(controller)
    return view
