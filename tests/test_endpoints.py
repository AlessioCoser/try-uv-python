"""Tests for the web endpoints."""

from typing import cast
from unittest.mock import Mock

from litestar.testing import TestClient

from src.bootstrap_app import bootstrap_app
from src.quote import Quote
from src.quote_repository import QuotesRepository


# def test_quote_endpoint_returns_html_response():
#     mockQuotesRepo = cast(QuotesRepository, Mock())
#     mockQuotesRepo.get_all_quotes = Mock()
#     mockQuotesRepo.get_all_quotes.return_value = [
#         Quote(text="Test quote", reference="https://example.com/")
#     ]
#     app = bootstrap_app(quotes_repository=lambda: mockQuotesRepo)
#     # app = bootstrap_app()
#
#     with TestClient(app=app) as client:
#         response = client.get("/quote")
#         assert response.status_code == 200
#         assert "text/html" in response.headers.get("content-type", "")


# def test_quote_endpoint_returns_complete_html_document():
#     app = bootstrap_app(
#         lambda: [Quote(text="Test quote for display", reference="https://example.com/")]
#     )
#
#     with TestClient(app=app) as client:
#         response = client.get("/quote")
#         content = response.text
#
#     assert response.status_code == 200
#     assert "<html>" in content
#     assert "<head>" in content
#     assert "<style>" in content
#     assert "<body>" in content
#     assert "Test quote for display" in content
#
#
# def test_quote_endpoint_renders_quote_with_reference():
#     app = bootstrap_app(
#         lambda: [
#             Quote(
#                 text="Simplicity--the art of maximizing the amount of work not done--is essential.",
#                 reference="https://agilemanifesto.org/principles.html",
#             )
#         ]
#     )
#
#     with TestClient(app=app) as client:
#         response = client.get("/quote")
#         content = response.text
#         assert response.status_code == 200
#         assert "<html>" in content
#         assert "&ldquo;" in content and "&rdquo;" in content
#         assert (
#             "Simplicity--the art of maximizing the amount of work not done--is essential."
#             in content
#         )
#         assert 'href="https://agilemanifesto.org/principles.html"' in content
#         assert ">agilemanifesto.org/principles.html<" in content
#         assert 'target="_blank"' in content
