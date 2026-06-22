"""
FILE: backend/app/agents/tools/bm25_search.py
PURPOSE: LangGraph tool that performs BM25 keyword search over indexed chunks.

PRD SECTION REFERENCE: Section 10.2 - Keyword RAG (BM25)

WHAT TO BUILD:
- Provide an async function bm25_search(query, tenant_id, top_k) that:
  1. Tokenizes the query text.
  2. Searches the per-tenant BM25 index built over MySQL chunks table content + section fields.
  3. Optionally combines with schema field synonyms and search hints.
  4. Returns ranked chunk results.

KEY REQUIREMENTS:
- BM25 index must be tenant-scoped (or filtered by tenant_id at query time).
- Full-text search should cover chunk content and section columns.
- Each result must include: content, source_document, page_number, section, score, content_type, chunk_id.
- Use the existing app.rag.keyword_rag.KeywordRAG class for the actual search logic.
- Handle missing index gracefully (return empty list and log warning).

DATA MODELS / SCHEMAS USED:
- MySQL chunks table schema (PRD 7.3): id, tenant_id, document_id, knowledge_base_id, content_type, content, page_number, section, metadata.
- Chunk result schema: {id, content, score, metadata}.

DEPENDENCIES (already in file):
- app.rag.keyword_rag.KeywordRAG

ACCEPTANCE CRITERIA:
- [ ] Returns List[dict] of chunks sorted by BM25 score (desc).
- [ ] All queries are scoped to tenant_id.
- [ ] Handles missing/unbuilt index gracefully.
- [ ] top_k defaults to 5 and is configurable.
- [ ] Synonyms and search hints improve recall when provided.

TODO: Replace all stub code below with full working implementation.
"""

"""Tool: BM25 keyword search for LangGraph agents."""

from typing import List

from app.rag.keyword_rag import KeywordRAG


async def bm25_search(query: str, tenant_id: int, top_k: int = 5) -> List[dict]:
    """Search BM25 index for relevant chunks.

    Args:
        query: Query text.
        tenant_id: Tenant scope.
        top_k: Number of results.

    Returns:
        List of chunk dictionaries.
    """
    rag = KeywordRAG()
    return await rag.search(query, tenant_id, top_k=top_k)
