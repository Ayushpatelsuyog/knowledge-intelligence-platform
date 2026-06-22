"""
FILE: backend/app/agents/tools/neo4j_search.py
PURPOSE: LangGraph tool that performs graph traversal search in Neo4j for standards, clauses, tables, and properties.

PRD SECTION REFERENCE: Section 10.3 - Graph RAG (Neo4j)

WHAT TO BUILD:
- Provide an async function neo4j_search(query, tenant_id, top_k) that:
  1. Extracts entity names / standard codes from the query (or accepts structured parameters).
  2. Runs Cypher queries against the knowledge graph to retrieve relevant subgraphs.
  3. Typical pattern:
     MATCH (t:Tenant {id: $tenant_id})-[:OWNS]->(s:Standard {code: $standard_code})
     MATCH (s)-[:HAS_PART*0..2]->(p)-[:HAS_CLAUSE]->(c)-[:HAS_TABLE]->(tbl)-[:HAS_PROPERTY]->(prop)
     WHERE prop.name CONTAINS $property_name
     RETURN s, p, c, tbl, prop
  4. Formats results as a list of subgraph dicts.

KEY REQUIREMENTS:
- All Cypher queries MUST filter by tenant_id.
- Query patterns should support: Standard -> Part -> Clause -> Table -> Property chains.
- Results must include node labels, properties, and relationship types.
- Use the existing app.rag.graph_rag.GraphRAG class for search logic.
- Handle Neo4j connection errors gracefully.

DATA MODELS / SCHEMAS USED:
- Neo4j graph schema (PRD 10.3):
  (:Tenant {id}), (:Standard {id, name, code, tenant_id}), (:Part {id, name, tenant_id}),
  (:Clause {id, number, title, tenant_id}), (:Table {id, number, title, tenant_id}),
  (:Property {id, name, value, unit, tenant_id}), (:Document {id, file_name, tenant_id}), (:Chunk {id, content_type, tenant_id})
- Relationships: HAS_PART, HAS_CLAUSE, HAS_TABLE, HAS_PROPERTY, HAS_CHUNK, REFERENCES, RELATED_TO.

DEPENDENCIES (already in file):
- app.rag.graph_rag.GraphRAG

ACCEPTANCE CRITERIA:
- [ ] Returns List[dict] where each dict represents a subgraph or entity.
- [ ] All Cypher queries include tenant_id parameter.
- [ ] Supports standard code lookup, property name containment, and multi-hop traversal.
- [ ] Handles Neo4j errors gracefully (return empty list).
- [ ] top_k defaults to 5 and limits returned subgraphs.

TODO: Replace all stub code below with full working implementation.
"""

"""Tool: Neo4j graph search for LangGraph agents."""

from typing import List

from app.rag.graph_rag import GraphRAG


async def neo4j_search(query: str, tenant_id: int, top_k: int = 5) -> List[dict]:
    """Search Neo4j graph for relevant entities and subgraphs.

    Args:
        query: Query text.
        tenant_id: Tenant scope.
        top_k: Number of results.

    Returns:
        List of graph result dictionaries.
    """
    rag = GraphRAG()
    return await rag.search(query, tenant_id, top_k=top_k)
