from dataclasses import dataclass, field


@dataclass
class Cookie:
    key: str
    value: str
    max_age: int
    path: str = "/"


@dataclass
class HttpRequest:
    body: dict | None = None
    param: dict | None = None


@dataclass
class HttpResponse:
    status_code: int
    body: dict | None = field(default_factory=dict)
    cookies: list[Cookie] = field(default_factory=list)
