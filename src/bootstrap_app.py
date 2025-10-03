from typing import Callable

from litestar import Litestar
from litestar.di import Provide


from src.incrementer import Incrementer
from src.quote_controller import QuoteController
from src.quote_repository import QuotesRepository
from src.some_api_controller import SomeApiController


def build_deps(
    incrementer: Callable[[], Incrementer] = lambda: Incrementer(3),
    quotes_repository: Callable[[], QuotesRepository] = QuotesRepository,
):
    return {
        "incrementer": Provide(incrementer),
        "quotes_repository": Provide(quotes_repository),
    }


def bootstrap_app(
    incrementer: Callable[[], Incrementer] = lambda: Incrementer(3),
    quotes_repository: Callable[[], QuotesRepository] = QuotesRepository,
) -> Litestar:
    return Litestar(
        route_handlers=[SomeApiController, QuoteController],
        dependencies={
            "incrementer": Provide(incrementer),
            "quotes_repository": Provide(quotes_repository),
        },
    )
