from src.controllers.auth.sign_out_controller import SignOutController
from src.models.repositories.refresh_tokens_repository import RefreshTokensRepository
from src.views.auth.sign_out_view import SignOutView


def sign_out_composer():
    return SignOutView(SignOutController(RefreshTokensRepository()))
