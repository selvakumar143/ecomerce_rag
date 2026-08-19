import re
from bs4 import BeautifulSoup
from .models import Product


def clean_html(html: str) -> str:
    """Convert Shopify body_html into clean searchable text."""
    if not html:
        return ""

    soup = BeautifulSoup(html, "html.parser")

    # Remove elements that should not contribute to product text.
    for tag in soup(["script", "style", "noscript"]):
        tag.decompose()

    text = soup.get_text(separator=" ", strip=True)
    text = re.sub(r"\\s+", " ", text)
    return text.strip()


def normalize_tags(tags) -> list[str]:
    """Accept Shopify's comma-separated tag string or a list."""
    if not tags:
        return []

    if isinstance(tags, list):
        return [str(x).strip() for x in tags if str(x).strip()]

    return [
        item.strip()
        for item in str(tags).split(",")
        if item.strip()
    ]


def product_to_text(product: Product) -> str:
    """Create the text that will be embedded for semantic retrieval."""
    description = clean_html(product.body_html)
    tags = ", ".join(product.tags)

    return f"""Product Title:
{product.title}

Brand:
{product.vendor}

Product Type:
{product.product_type}

Description:
{description}

Tags:
{tags}
""".strip()


def normalize_product(raw: dict) -> Product:
    """Convert a Shopify product dictionary into our normalized model."""
    product = Product(
        id=str(raw.get("id", "")),
        title=str(raw.get("title", "")),
        vendor=str(raw.get("vendor", "")),
        product_type=str(raw.get("product_type", "")),
        handle=str(raw.get("handle", "")),
        body_html=str(raw.get("body_html", "") or ""),
        tags=normalize_tags(raw.get("tags", [])),
        template_suffix=str(raw.get("template_suffix", "") or ""),
        published_scope=str(raw.get("published_scope", "") or ""),
        created_at=str(raw.get("created_at", "") or ""),
        updated_at=str(raw.get("updated_at", "") or ""),
        published_at=str(raw.get("published_at", "") or ""),
    )

    product.search_text = product_to_text(product)
    return product
