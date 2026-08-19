# E-commerce Product RAG

A learning-focused Python module for Shopify-style product ingestion,
semantic product search, metadata filtering, and grounded AI summary
prompt generation.

## Architecture

Shopify Product
    |
    v
HTML Cleaning
    |
    v
Product Normalization
    |
    v
Search Text
    |
    v
Sentence Transformer
    |
    v
FAISS
    |
    v
Semantic Product Search
    |
    v
Metadata Filtering
    |
    v
LLM Summary Prompt

## Setup

Create a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

On Windows:

```powershell
.venv\Scripts\activate
```

Install:

```bash
pip install -r requirements.txt
```

Run:

```bash
python main.py
```

The first execution downloads the Sentence Transformer model.

## Package Structure

```text
ecommerce_rag/
├── __init__.py
├── models.py
├── ingestion.py
├── search.py
├── summary.py
└── data.py

main.py
requirements.txt
README.md
```

## Important Production Note

This project intentionally uses FAISS so the RAG mechanics are easy to
understand.

For a production Shopify catalog, replace the FAISS layer with OpenSearch
or another vector-capable search engine and perform metadata filtering
inside the search engine.

The next implementation step should add:

1. BM25 + vector hybrid search
2. Reranking
3. OpenSearch
4. Product variants and inventory metadata
5. Reviews and FAQ retrieval
6. LLM summary generation
7. FastAPI APIs
8. Redis caching
9. Evaluation
