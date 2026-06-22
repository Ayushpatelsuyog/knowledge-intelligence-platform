"""
FILE: backend/app/rag/keyword_rag.py
PURPOSE: Sparse keyword retrieval using BM25 over MySQL chunks.

PRD SECTION REFERENCE: Section 10.2 - Keyword RAG (BM25)

WHAT TO BUILD:
- Implement KeywordRAG class that:
  1. Builds a per-tenant BM25 index from the MySQL chunks table (content + section columns).
  2. Searches the index using tokenized queries.
  3. Supports incremental updates when new documents are added.
  4. Combines with schema field synonyms and search hints for expanded recall.

KEY REQUIREMENTS:
- Index must be scoped to tenant_id (either separate indexes or tenant-filtered queries).
- Tokenization should be appropriate for English + technical terms (whitespace + punctuation split).
- BM25 parameters (k1, b) should be configurable or use BM25Okapi defaults.
- Return chunks with metadata: content, source_document, page_number, section, score, content_type, chunk_id.
- Handle missing index gracefully (return empty list and log warning).

DATA MODELS / SCHEMAS USED:
- MySQL chunks table schema (PRD 7.3): id, tenant_id, document_id, knowledge_base_id, content_type, content, page_number, section, metadata.
- Chunk result schema: {id, content, score, metadata: {source_document, page_number, section, content_type}}.

DEPENDENCIES (already in file):
- rank_bm25.BM25Okapi

ACCEPTANCE CRITERIA:
- [ ] build_index creates a BM25 index for a tenant from chunk list.
- [ ] search returns List[dict] sorted by BM25 score (desc).
- [ ] add_documents updates existing index incrementally.
- [ ] All queries are scoped to tenant_id.
- [ ] Handles missing index gracefully.
- [ ] Synonyms/search hints improve query coverage when provided.

TODO: Replace all stub code below with full working implementation.
"""

"""Keyword-based RAG using BM25."""

from typing import List, Optional

from rank_bm25 import BM25Okapi


class KeywordRAG:
    """Sparse keyword retrieval using BM25.

    TODO: Maintain per-tenant BM25 indexes.
    """

    def __init__(self) -> None:
        """Initialize Keyword RAG."""
        self._indexes: dict = {}

    async def build_index(self, tenant_id: int, chunks: List[dict]) -> None:
        """Build BM25 index for a tenant.

        Args:
            tenant_id: Tenant scope.
            chunks: List of chunks with tokenized text.
        """
        raise NotImplementedError("TODO: implement BM25 index build")

    async def search(
        self,
        query: str,
        tenant_id: int,
        top_k: int = 5,
    ) -> List[dict]:
        """Search for relevant chunks via BM25.

        Args:
            query: Query text.
            tenant_id: Tenant scope.
            top_k: Number of results.

        Returns:
            List of retrieved chunks with scores.
        """
        raise NotImplementedError("TODO: implement BM25 search")

    async def add_documents(self, tenant_id: int, chunks: List[dict]) -> None:
        """Add new chunks to existing BM25 index.

        Args:
            tenant_id: Tenant scope.
            chunks: New chunks.
        """
        raise NotImplementedError("TODO: implement BM25 incremental update")
