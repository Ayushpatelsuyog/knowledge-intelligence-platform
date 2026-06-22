"""
FILE: backend/app/agents/tools/multi_hop_search.py
PURPOSE: LangGraph tool that performs multi-hop retrieval for reference resolution across documents.

PRD SECTION REFERENCE: Section 10.5 - Multi-Hop RAG

WHAT TO BUILD:
- Provide an async function multi_hop_search(query, tenant_id, max_hops, top_k) that:
  1. Detects references in the query (e.g., "IS1554 Table 2", "Clause 3.2").
  2. Uses graph traversal (Neo4j) + vector/keyword search to resolve the reference chain:
     Standard -> Part -> Clause -> Table -> Property.
  3. At each hop, retrieves the next level of context and refines the query.
  4. Aggregates and deduplicates chunks across hops.
  5. Returns the combined evidence.

KEY REQUIREMENTS:
- Must enforce tenant isolation at every hop.
- Should combine vector RAG, graph RAG, and keyword RAG at each hop.
- LLM reasoning may be used to fill missing hops (e.g., infer the table from a clause reference).
- If a hop cannot be resolved, log the gap but continue with available evidence.
- Use the existing app.rag.multi_hop_rag.MultiHopRAG class.

DATA MODELS / SCHEMAS USED:
- Neo4j graph schema (PRD 10.3): Standard, Part, Clause, Table, Property, Chunk nodes.
- Chunk result schema: {id, content, score, metadata, hop_number}.

DEPENDENCIES (already in file):
- app.rag.multi_hop_rag.MultiHopRAG

ACCEPTANCE CRITERIA:
- [ ] Returns List[dict] of chunks aggregated across all hops.
- [ ] Each chunk indicates its hop_number and source hop query.
- [ ] Reference detection covers common patterns: Standard codes, Clause numbers, Table numbers.
- [ ] Tenant isolation maintained across all hops.
- [ ] max_hops defaults to 3; stops early if no new evidence is found.
- [ ] Handles unresolved hops gracefully (log warning, do not fail).

TODO: Replace all stub code below with full working implementation.
"""

"""Tool: Multi-hop search for LangGraph agents."""

from typing import List

from app.rag.multi_hop_rag import MultiHopRAG


async def multi_hop_search(
    query: str, tenant_id: int, max_hops: int = 3, top_k: int = 5
) -> List[dict]:
    """Perform multi-hop retrieval across documents.

    Args:
        query: Initial query.
        tenant_id: Tenant scope.
        max_hops: Maximum retrieval hops.
        top_k: Results per hop.

    Returns:
        Aggregated list of retrieved chunks.
    """
    rag = MultiHopRAG()
    return await rag.search(query, tenant_id, max_hops=max_hops, top_k=top_k)
