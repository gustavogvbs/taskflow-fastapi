from uuid import UUID

from src.drivers.interface.jwt_handler_interface import IJwtHandler
from src.drivers.interface.password_handler_interface import IPasswordHandler
from src.errors.types.http_unauthorized import HttpUnauthorizedError
from src.models.entities.user import User
from src.models.repositories.interface.users_repository_interface import IUsersRepository

from .interface.sign_in_interface import ISignInController


class SignInController(ISignInController):
    def __init__(
        self,
        users_repository: IUsersRepository,
        password_handler: IPasswordHandler,
        jwt_handler: IJwtHandler,
    ):
        self.__repo = users_repository
        self.__password_handler = password_handler
        self.__jwt_handler = jwt_handler

    async def execute(self, email: str, password: str) -> dict:
        user = await self.__finder_user(email=email)

        if not self.__validate_password(password=password, hashed_password=user.password):
            raise HttpUnauthorizedError("Invalid email or password")

        token = self.__create_jwt(user_id=user.id)

        return self.__format_response(token=token)

    async def __finder_user(self, email: str) -> User:
        user = await self.__repo.get_user_by_email(email=email)

        if not user:
            raise HttpUnauthorizedError("Invalid email or password")
        return user

    def __validate_password(self, password: str, hashed_password: str) -> bool:
        return self.__password_handler.check_password(password, hashed_password)

    def __create_jwt(self, user_id: UUID) -> str:
        payload = {"user_id": str(user_id)}
        token = self.__jwt_handler.generate(payload)
        return token

    def __format_response(self, token: str) -> dict:
        return {"access_token": token}
