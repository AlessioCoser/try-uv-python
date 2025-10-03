from dataclasses import dataclass
from typing import Annotated

from litestar import Controller, get, post
from litestar.openapi.spec import Example
from litestar.params import Body, Parameter

from src.incrementer import Incrementer


@dataclass(frozen=True, kw_only=True)
class SomeApiRequestBody:
    message: str

    def __post_init__(self):
        if not self.message:
            raise ValueError("Message cannot be empty")


@dataclass(frozen=True, kw_only=True)
class SomeApiResponse:
    message: str
    other: bool


class SomeApiController(Controller):
    @get("/some-api2")
    async def some_api2(self, incrementer: Incrementer) -> dict[str, int]:
        integer1 = incrementer.increment()
        integer2 = incrementer.increment()
        print(f"some-api2 {integer1} | {integer2}")
        return {"int": integer2}

    @post("/some-api")
    async def some_api(
        self,
        data: Annotated[
            SomeApiRequestBody,
            Body(examples=[Example(value={"message": "questo messaggio"})]),
        ],
        other: Annotated[
            bool | None,
            Parameter(
                title="Other variable",
                description="This variable is optional and must be a boolean if defined",
            ),
        ],
        incrementer: Incrementer,
    ) -> SomeApiResponse:
        integer = incrementer.increment()
        print(f"some-api {integer}")
        return SomeApiResponse(message=data.message, other=other or False)
