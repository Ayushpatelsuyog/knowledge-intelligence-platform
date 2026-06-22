"""
FILE: backend/app/agents/tools/qdrant_search.py
PURPOSE: LangGraph tool that performs vector semantic search against Qdrant.

PRD SECTION REFERENCE: Section 10.1 - Vector RAG (Qdrant)

WHAT TO BUILD:
- Provide an async function qdrant_search(query, tenant_id, top_k) that:
  1. Embeds the query using the configured embedding model (embeddinggemma).
  2. Searches the Qdrant collection "akip_chunks" with a tenant-aware payload filter.
  3. Returns ranked chunk results.

KEY REQUIREMENTS:
- Collection name must be "akip_chunks" (PRD 10.1).
- Payload filter MUST include tenant_id and optionally knowledge_base_id.
- Each result must include: content, source_document, page_number, section, score, content_type, qdrant_id.
- Use the existing app.rag.vector_rag.VectorRAG class for the actual search logic.
- Handle Qdrant connection errors gracefully (return empty list and log error).

DATA MODELS / SCHEMAS USED:
- Qdrant payload schema (PRD 10.1): tenant_id, document_id, knowledge_base_id, content_type, content, page_number, section, metadata.
- Chunk result schema: {id, content, score, metadata: {source_document, page_number, section, content_type}}.

DEPENDENCIES (already in file):
- app.rag.vector_rag.VectorRAG

ACCEPTANCE CRITERIA:
- [ ] Returns List[dict] of chunks sorted by relevance score (desc).
- [ ] All queries are filtered by tenant_id.
- [ ] Handles Qdrant unavailability gracefully (empty list, no crash).
- [ ] top_k defaults to 5 and is configurable.

TODO: Replace all stub code below with full working implementation.
"""

"""Tool: Qdrant vector search for LangGraph agents."""

from typing import List

from app.rag.vector_rag import VectorRAG


async def qdrant_search(query: str, tenant_id: int, top_k: int = 5) -> List[dict]:
    """Search Qdrant for relevant vector chunks.

    Args:
        query: Query text.
        tenant_id: Tenant scope.
        top_k: Number of results.

    Returns:
        List of chunk dictionaries.
    """
    rag = VectorRAG()
    return await rag.search(query, tenant_id, top_k=top_k)
