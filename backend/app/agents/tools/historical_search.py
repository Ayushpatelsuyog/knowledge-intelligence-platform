"""
FILE: backend/app/agents/tools/historical_search.py
PURPOSE: LangGraph tool that queries past approved extractions as few-shot examples.

PRD SECTION REFERENCE: Section 10.4 - Historical RAG

WHAT TO BUILD:
- Provide an async function historical_search(db, query, tenant_id, schema_id, top_k) that:
  1. Searches the MySQL extractions table (layer = "approved") for similar records.
  2. Uses vector embeddings of record summaries + schema context for semantic similarity.
  3. Weights recent approvals higher than older ones.
  4. Returns high-confidence historical records as few-shot examples.

KEY REQUIREMENTS:
- Must query only extractions with layer="approved" and status="approved".
- Must filter by tenant_id; schema_id is optional but strongly recommended.
- Results should include: record_index, data (JSON), evidence (JSON), confidence, job_id, created_at.
- Use the existing app.rag.historical_rag.HistoricalRAG class.
- If no historical data exists, return an empty list (do not fail).

DATA MODELS / SCHEMAS USED:
- MySQL extractions table schema (PRD 7.3): id, tenant_id, job_id, layer, record_index, data, evidence, confidence, status, approved_by, approved_at, version.
- Historical result schema: {record_index, data, evidence, confidence, job_id, created_at, similarity_score}.

DEPENDENCIES (already in file):
- sqlalchemy.ext.asyncio.AsyncSession
- app.rag.historical_rag.HistoricalRAG

ACCEPTANCE CRITERIA:
- [ ] Returns List[dict] of approved historical extractions sorted by relevance/recency.
- [ ] Filters by tenant_id and optional schema_id.
- [ ] Weights recent approvals higher.
- [ ] Gracefully handles empty history (return []).
- [ ] top_k defaults to 5.

TODO: Replace all stub code below with full working implementation.
"""

"""Tool: Historical extraction search for LangGraph agents."""

from typing import List, Optional

from sqlalchemy.ext.asyncio import AsyncSession

from app.rag.historical_rag import HistoricalRAG


async def historical_search(
    db: AsyncSession,
    query: str,
    tenant_id: int,
    schema_id: Optional[int] = None,
    top_k: int = 5,
) -> List[dict]:
    """Search historical extractions for similar patterns.

    Args:
        db: Database session.
        query: Query text.
        tenant_id: Tenant scope.
        schema_id: Optional schema filter.
        top_k: Number of results.

    Returns:
        List of historical extraction dictionaries.
    """
    rag = HistoricalRAG()
    return await rag.search(db, query, tenant_id, schema_id=schema_id, top_k=top_k)
