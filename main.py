from ecommerce_rag.data import SHOPIFY_PRODUCTS
from ecommerce_rag.ingestion import normalize_product
from ecommerce_rag.search import ProductSearchEngine
from ecommerce_rag.summary import build_summary_prompt


def main():
    # ---------------------------------------------
    # 1. Normalize Shopify data
    # ---------------------------------------------
    products = [
        normalize_product(raw)
        for raw in SHOPIFY_PRODUCTS
    ]

    # ---------------------------------------------
    # 2. Build vector search index
    # ---------------------------------------------
    engine = ProductSearchEngine()

    engine.build(products)

    # ---------------------------------------------
    # 3. Product search
    # ---------------------------------------------
    queries = [
        "comfortable pants for travel",
        "straight leg work pants",
        "soft stretchy pants",
        "BlissClub Sailor Pants",
    ]

    for query in queries:
        print("\n" + "=" * 70)
        print("QUERY:", query)
        print("=" * 70)

        results = engine.search(
            query=query,
            top_k=3,
        )

        for rank, result in enumerate(results, start=1):
            print(
                f"{rank}. "
                f"{result.product.title} | "
                f"similarity={result.similarity:.4f} | "
                f"distance={result.distance:.4f}"
            )

    # ---------------------------------------------
    # 4. Metadata filtering
    # ---------------------------------------------
    print("\n" + "=" * 70)
    print("FILTERED SEARCH")
    print("=" * 70)

    results = engine.search(
        query="comfortable pants",
        top_k=3,
        vendor="BlissClub",
        product_type="Sailor Pants",
    )

    for result in results:
        print(
            result.product.title,
            result.product.vendor,
            result.product.product_type,
        )

    # ---------------------------------------------
    # 5. Build AI summary prompt
    # ---------------------------------------------
    product = products[0]

    print("\n" + "=" * 70)
    print("SUMMARY PROMPT")
    print("=" * 70)

    print(build_summary_prompt(product))


if __name__ == "__main__":
    main()
