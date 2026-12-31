from uuid import UUID

from src.drivers.interface.password_handler_interface import IPasswordHandler
from src.errors.types.http_conflict import HttpConflictError
from src.models.repositories.interface.users_repository_interface import IUsersRepository

from .interface.sign_up_interface import ISignUpController
from .interface.token_issuer_interface import ITokenIssuer


class SignUpController(ISignUpController):
    def __init__(
        self,
        users_repository: IUsersRepository,
        password_handler: IPasswordHandler,
        token_issuer: ITokenIssuer,
    ):
        self.__repo = users_repository
        self.__password_handler = password_handler
        self.__token_issuer = token_issuer

    async def execute(self, user_data: dict) -> dict:
        await self.__validate_if_user_exists(email=user_data["email"])

        hashed_password = self.__encrypt_password(password=user_data["password"])
        user_info = {
            **user_data,
            "password": hashed_password,
        }

        user_id = await self.__register_user(user_info=user_info)

        tokens = await self.__token_issuer.issue(user_id=user_id)

        return self.__format_response(tokens=tokens)

    async def __register_user(self, user_info: dict) -> UUID:
        user_id = await self.__repo.insert_user(user_info=user_info)
        return user_id

    async def __validate_if_user_exists(self, email: str) -> None:
        user = await self.__repo.get_user_by_email(email=email)

        if user:
            raise HttpConflictError("A user with this email already exists")

    def __encrypt_password(self, password: str) -> str:
        hashed_password = self.__password_handler.encrypt_password(password=password)
        return hashed_password

    def __format_response(self, tokens: dict) -> dict:
        return {**tokens, "data": {"access": True}}
