from .models import Product


def build_summary_prompt(product: Product) -> str:
    """Create a grounded LLM prompt for product-summary generation."""
    description = product.search_text or product_to_fallback_text(product)

    return f"""You are an e-commerce product assistant.

Create a concise, accurate product summary using ONLY the product
information below.

Do not invent:
- prices
- colors
- sizes
- materials
- care instructions
- availability
- shipping information
- return policies
- product features not present in the source

Product:
{product.title}

Brand:
{product.vendor}

Product Type:
{product.product_type}

Source Content:
{description}

Return JSON with exactly these fields:
{{
  "summary": "2-3 sentence summary",
  "key_benefits": ["benefit 1", "benefit 2"],
  "best_for": ["use case 1", "use case 2"]
}}
"""


def product_to_fallback_text(product: Product) -> str:
    return f"""Title: {product.title}
Brand: {product.vendor}
Product Type: {product.product_type}
Description: {product.body_html}
Tags: {", ".join(product.tags)}
"""
