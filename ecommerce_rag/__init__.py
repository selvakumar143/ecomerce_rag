"""E-commerce RAG package: product ingestion, semantic search and summary prompting."""

from .models import Product, SearchResult
from .ingestion import clean_html, product_to_text, normalize_product
from .search import ProductSearchEngine
from .summary import build_summary_prompt

__all__ = [
    "Product",
    "SearchResult",
    "clean_html",
    "product_to_text",
    "normalize_product",
    "ProductSearchEngine",
    "build_summary_prompt",
]
