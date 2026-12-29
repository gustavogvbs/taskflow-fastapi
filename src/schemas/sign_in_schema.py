from typing import Annotated

from pydantic import AfterValidator, BaseModel, EmailStr

from src.schemas.types.password import validate_bcrypt_size


class SignInSchema(BaseModel):
    email: EmailStr
    password: Annotated[str, AfterValidator(validate_bcrypt_size)]
