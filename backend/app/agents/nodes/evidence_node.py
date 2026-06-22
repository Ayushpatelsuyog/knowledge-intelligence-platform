"""
FILE: backend/app/agents/nodes/evidence_node.py
PURPOSE: LangGraph node that generates source references (evidence) for every extracted field value.

PRD SECTION REFERENCE: Section 9.3 - Agent #11: Evidence Agent; Section 2 - North Star Metrics (Evidence Coverage 100%)

WHAT TO BUILD:
- For each record in state["validated_records"], and for each field value that is NOT "NOT_FOUND":
  - Map the value back to the most relevant chunk(s) in state["retrieved_chunks"].
  - Compute confidence based on chunk relevance score and source reliability.
  - Build evidence object:
    {
      value: <extracted value>,
      confidence: <float 0-1>,
      source_document: <filename>,
      source_page: <int>,
      source_section: <string>,
      source_chunk_id: <chunk uuid>,
      extraction_method: "schema_extraction_agent + normalization + rules",
      chunk_snippet: <relevant text snippet>
    }
- For fields with value "NOT_FOUND", set evidence = null or {value: "NOT_FOUND", confidence: 0.0}.
- Store the evidence map in state["evidence"]: {record_index -> {field_name -> evidence_object}}.

KEY REQUIREMENTS:
- Evidence coverage must be 100%: every field must have an evidence entry (even if null).
- Confidence must be a float between 0 and 1.
- source_chunk_id must reference a real chunk from retrieved_chunks.
- If multiple chunks support a value, choose the highest-relevance one or merge snippets.
- Tenant isolation is implicit because retrieved_chunks are already tenant-filtered.

DATA MODELS / SCHEMAS USED:
- AgentState fields: validated_records, retrieved_chunks, evidence, logs, errors.
- Evidence schema (PRD 8.3): value, confidence, source_document, source_page, source_section, source_chunk_id, extraction_method.

DEPENDENCIES (already in file):
- app.agents.state.AgentState

ACCEPTANCE CRITERIA:
- [ ] Returns dict update with "evidence" map.
- [ ] Every field in every record has an evidence entry.
- [ ] NOT_FOUND fields have confidence 0.0 and null/empty source references.
- [ ] source_chunk_id matches an existing chunk id.
- [ ] chunk_snippet is a short (<=300 char) relevant excerpt.
- [ ] Logs a summary: total fields, fields with evidence, NOT_FOUND count.

TODO: Replace all stub code below with full working implementation.
"""

"""LangGraph node: Evidence generation."""

from app.agents.state import AgentState


def evidence_node(state: AgentState) -> dict:
    """Generate evidence links (page, bbox, snippet) for each extracted field.

    Args:
        state: Current agent state.

    Returns:
        State update with evidence list.
    """
    # TODO: Map extracted fields back to source text and coordinates
    return {"evidence": []}
