from typing import Protocol, runtime_checkable

from src.quote import Quote


@runtime_checkable  # se non metto questa annotation rimangono totalmente virtuali, questo mi permette di usare il protocol anche come dipendenza in litestar
class GetAllQuotes(Protocol):
    def __call__(self) -> list[Quote]: ...


class GetRandomQuoteUseCase:
    def __init__(self, get_all_quotes: GetAllQuotes):
        self.get_all_quotes: GetAllQuotes = get_all_quotes

    def __call__(self) -> Quote:
        quotes = self.get_all_quotes()
        return quotes[0]
