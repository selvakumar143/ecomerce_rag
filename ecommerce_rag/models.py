from dataclasses import dataclass, field
from typing import Any


@dataclass
class Product:
    id: str
    title: str
    vendor: str = ""
    product_type: str = ""
    handle: str = ""
    body_html: str = ""
    tags: list[str] = field(default_factory=list)
    template_suffix: str = ""
    published_scope: str = ""
    created_at: str = ""
    updated_at: str = ""
    published_at: str = ""
    metadata: dict[str, Any] = field(default_factory=dict)
    search_text: str = ""


@dataclass
class SearchResult:
    product: Product
    distance: float
    similarity: float
