from pydantic import BaseModel, EmailStr

from src.schemas.types.password import Password


class CreateUserSchema(BaseModel):
    name: str
    full_name: str
    email: EmailStr
    password: Password
