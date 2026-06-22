"""
FILE: backend/app/agents/nodes/knowledge_resolution_node.py
PURPOSE: LangGraph node that resolves standards, clauses, references, and cross-references against the knowledge graph.

PRD SECTION REFERENCE: Section 9.3 - Agent #3: Knowledge Resolution Agent; Section 10.3 - Graph RAG (Neo4j)

WHAT TO BUILD:
- Read state["structures"] and extract all reference strings (e.g., "IS1554", "Clause 3.2", "Table 2").
- Query Neo4j knowledge graph to resolve each reference to canonical entities:
  (:Standard)-[:HAS_PART]->(:Part)-[:HAS_CLAUSE]->(:Clause)-[:HAS_TABLE]->(:Table)-[:HAS_PROPERTY]->(:Property)
- Build a resolved knowledge map: {reference -> {entity_type, entity_id, canonical_name, properties, path}}
- For unresolved references, log a warning (do NOT hallucinate entities).

KEY REQUIREMENTS:
- Output populates state["knowledge"] as dict: {resolved: {...}, unresolved: [...]}.
- All Neo4j queries must filter by tenant_id (state["tenant_id"]).
- Use app.graph.neo4j_client.Neo4jClient for queries.
- If a standard is not in the graph, leave it unresolved; downstream nodes will work with raw text.
- NOT_FOUND policy: unresolved references remain unresolved; never fabricate entity properties.

DATA MODELS / SCHEMAS USED:
- AgentState fields: structures, knowledge, tenant_id, logs, errors.
- Neo4j graph schema (PRD 10.3): Standard, Part, Clause, Table, Property, Document, Chunk nodes.

DEPENDENCIES (already in file):
- app.agents.state.AgentState
- app.graph.neo4j_client (expected to be used)

ACCEPTANCE CRITERIA:
- [ ] Returns dict update with "knowledge" mapping.
- [ ] Resolved references contain entity_type, entity_id, canonical_name, and graph path.
- [ ] Unresolved references are listed with the original text.
- [ ] All Cypher queries include tenant_id filter.
- [ ] Logs warnings for unresolved references.

TODO: Replace all stub code below with full working implementation.
"""

"""LangGraph node: Knowledge resolution (entity linking)."""

from app.agents.state import AgentState


def knowledge_resolution_node(state: AgentState) -> dict:
    """Resolve entities against knowledge graph and canonical values.

    Args:
        state: Current agent state.

    Returns:
        State update with resolved entities.
    """
    # TODO: Implement entity linking and canonicalization
    return {"entities": []}
