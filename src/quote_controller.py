from litestar import Controller, Response, get

from src.get_random_quote_usecase import GetAllQuotes, GetRandomQuoteUseCase
from src.quote import Quote
from src.quote_repository import QuotesRepository


class QuoteController(Controller):
    @get("/quote")
    async def quote_endpoint(
        self, quotes_repository: QuotesRepository
    ) -> Response[str]:
        quote = GetRandomQuoteUseCase(quotes_repository.get_all_quotes)()
        link = quote.link()
        html_content = f"""
           <html>
           <head>
               <style>
                   body {{
                       display: flex;
                       justify-content: center;
                       align-items: center;
                       height: 100vh;
                       margin: 0;
                       font-size: 2rem;
                       padding: 20px;
                       box-sizing: border-box;
                   }}
                   .quote {{
                       max-width: 800px;
                       text-align: center;
                       line-height: 1.4;
                       word-wrap: break-word;
                   }}
                   .double-quotes {{
                       height: 0px;
                       display: inline-block;
                       margin: 0 5px;
                       color: #888;
                       font-size: 3rem;
                       vertical-align: top;
                   }}
                   .reference {{
                       color: #888;
                       font-size: 1rem;
                       margin-top: .5rem;
                       display: block;
                   }}
               </style>
           </head>
           <body>
               <div class="quote">
                   <span class="double-quotes">&ldquo;</span>{quote.text}<span class="double-quotes">&rdquo;</span>
                   <a class="reference" href="{link.url}" target="_blank" rel="noopener noreferrer">{link.title}</a>
               </div>
           </body>
           </html>
           """
        return Response(content=html_content, media_type="text/html")
