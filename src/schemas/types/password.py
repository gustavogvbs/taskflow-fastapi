import re
from typing import Annotated

from pydantic import AfterValidator, Field


def validate_password(password: str) -> str:
    rules = [
        (r"[A-Z]", "Password must contain an uppercase letter"),
        (r"[a-z]", "Password must contain a lowercase letter"),
        (r"\d", "Password must contain a number"),
        (r"[!@#$%^&*(),.?\":{}|<>]", "Password must contain a special character"),
    ]

    for pattern, message in rules:
        if not re.search(pattern, password):
            raise ValueError(message)

    return password


def validate_bcrypt_size(password: str) -> str:
    if len(password.encode("utf-8")) > 72:
        raise ValueError("Password is too long")
    return password


Password = Annotated[
    str,
    Field(min_length=8),
    AfterValidator(validate_bcrypt_size),
    AfterValidator(validate_password),
]
