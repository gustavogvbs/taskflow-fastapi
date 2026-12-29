from uuid import UUID

from src.drivers.interface.jwt_handler_interface import IJwtHandler
from src.drivers.interface.password_handler_interface import IPasswordHandler
from src.errors.types.http_conflict import HttpConflictError
from src.models.repositories.interface.users_repository_interface import IUsersRepository

from .interface.sign_up_interface import ISignUpController


class SignUpController(ISignUpController):
    def __init__(
        self,
        users_repository: IUsersRepository,
        password_handler: IPasswordHandler,
        jwt_handler: IJwtHandler,
    ):
        self.__repo = users_repository
        self.__password_handler = password_handler
        self.__jwt_handler = jwt_handler

    async def execute(self, user_data: dict) -> dict:
        await self.__validate_if_user_exists(email=user_data["email"])

        hashed_password = self.__encrypt_password(password=user_data["password"])
        user_info = {
            **user_data,
            "password": hashed_password,
        }

        user_id = await self.__register_user(user_info=user_info)

        token = self.__create_jwt(user_id=user_id)

        return self.__format_response(token=token)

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

    def __create_jwt(self, user_id: UUID) -> str:
        payload = {"user_id": str(user_id)}
        token = self.__jwt_handler.generate(payload)
        return token

    def __format_response(self, token: str) -> dict:
        return {"access_token": token, "data": {"access": True}}
