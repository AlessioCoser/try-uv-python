from dataclasses import dataclass
from urllib.parse import urlparse


@dataclass(frozen=True, kw_only=True)
class QuoteLink:
    title: str
    url: str


@dataclass(frozen=True, kw_only=True)
class Quote:
    text: str
    reference: str

    def link(self) -> QuoteLink:
        parsed_url = urlparse(self.reference)
        link_text = parsed_url.netloc + parsed_url.path
        return QuoteLink(title=link_text, url=self.reference)
