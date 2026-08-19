from __future__ import annotations

import numpy as np
import faiss
from sentence_transformers import SentenceTransformer

from .models import Product, SearchResult


class ProductSearchEngine:
    """
    Simple local semantic product search engine.

    This version uses FAISS IndexFlatL2 for learning.
    For production-scale catalogs, replace the vector layer
    with OpenSearch/another vector database.
    """

    def __init__(
        self,
        model_name: str = "sentence-transformers/all-MiniLM-L6-v2",
    ):
        self.model = SentenceTransformer(model_name)
        self.products: list[Product] = []
        self.embeddings: np.ndarray | None = None
        self.index: faiss.Index | None = None

    def build(self, products: list[Product]) -> None:
        if not products:
            raise ValueError("At least one product is required.")

        self.products = products

        texts = [
            p.search_text or p.title
            for p in products
        ]

        embeddings = self.model.encode(
            texts,
            normalize_embeddings=False,
            show_progress_bar=True,
        )

        self.embeddings = np.asarray(
            embeddings,
            dtype="float32",
        )

        dimension = self.embeddings.shape[1]

        self.index = faiss.IndexFlatL2(dimension)
        self.index.add(self.embeddings)

    def _check_ready(self):
        if self.index is None or not self.products:
            raise RuntimeError(
                "Search engine is not built. Call build(products) first."
            )

    def search(
        self,
        query: str,
        top_k: int = 5,
        vendor: str | None = None,
        product_type: str | None = None,
        tags: list[str] | None = None,
    ) -> list[SearchResult]:
        """
        Semantic search with simple application-side metadata filtering.

        Note: filtering after FAISS retrieval can miss relevant products when
        the filtered catalog is large. OpenSearch should be used for
        production metadata + vector filtering.
        """
        self._check_ready()

        if not query.strip():
            raise ValueError("Query cannot be empty.")

        query_embedding = self.model.encode(
            [query],
            normalize_embeddings=False,
        )
        query_embedding = np.asarray(
            query_embedding,
            dtype="float32",
        )

        # Search all documents first so that metadata filtering can be
        # demonstrated with the local FAISS implementation.
        k = min(len(self.products), max(top_k * 10, top_k))
        distances, indices = self.index.search(query_embedding, k)

        normalized_tags = {
            t.lower().strip()
            for t in (tags or [])
        }

        results = []

        for distance, idx in zip(
            distances[0],
            indices[0],
        ):
            product = self.products[int(idx)]

            if vendor and product.vendor.lower() != vendor.lower():
                continue

            if (
                product_type
                and product.product_type.lower() != product_type.lower()
            ):
                continue

            if normalized_tags:
                product_tags = {
                    t.lower().strip()
                    for t in product.tags
                }

                if not normalized_tags.intersection(product_tags):
                    continue

            # L2 distance is lower-is-better.
            # This simple conversion is only for display/ranking intuition.
            similarity = 1.0 / (1.0 + float(distance))

            results.append(
                SearchResult(
                    product=product,
                    distance=float(distance),
                    similarity=similarity,
                )
            )

            if len(results) >= top_k:
                break

        return results

    def save(self, path: str) -> None:
        self._check_ready()
        faiss.write_index(self.index, path)

    def load_index(self, path: str) -> None:
        self.index = faiss.read_index(path)
