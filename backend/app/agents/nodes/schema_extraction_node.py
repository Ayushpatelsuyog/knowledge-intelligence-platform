"""
FILE: backend/app/agents/nodes/schema_extraction_node.py
PURPOSE: LangGraph node that extracts structured field values from retrieved context using the configured schema.

PRD SECTION REFERENCE: Section 9.3 - Agent #5: Schema Extraction Agent; Section 7.3 - Schema / Fields

WHAT TO BUILD:
- Load the schema definition from state["schema_id"] (via DB or cached service).
- For each field in schema.fields, construct an LLM prompt that includes:
  - Field name, label, type, required flag, description, validation rules.
  - Relevant retrieved chunks (from state["retrieved_chunks"]) and search_hints.
  - Document text / structures (from state["documents"], state["structures"]).
- Call LLM to extract the value for each field, returning a list of records (dicts).
- If a field has no supporting evidence in the context, return "NOT_FOUND" for that field.

KEY REQUIREMENTS:
- Output populates state["extracted_records"] as List[dict] (each dict is a record with field_name -> value).
- For list-type schemas (e.g., BOM items), return multiple records; for singleton schemas, return one record.
- All values must be typed according to schema field type (string, integer, float, boolean, enum, array, date, object).
- NOT_FOUND policy: if no chunk supports a field, value = "NOT_FOUND" and confidence = 0.0.
- Tenant isolation: schema lookup must enforce tenant_id.

DATA MODELS / SCHEMAS USED:
- AgentState fields: schema_id, retrieved_chunks, documents, structures, classifications, extracted_records, logs, errors.
- Field definition schema (PRD 7.3): id, name, label, type, required, description, validation, default, group, search_hints.

DEPENDENCIES (already in file):
- app.agents.state.AgentState

ACCEPTANCE CRITERIA:
- [ ] Returns dict update with "extracted_records" list.
- [ ] Each record contains all schema fields (missing = "NOT_FOUND").
- [ ] Values are typed correctly per schema definition.
- [ ] LLM prompt includes relevant chunks and search hints.
- [ ] Required fields missing evidence are flagged in errors.

TODO: Replace all stub code below with full working implementation.
"""

"""LangGraph node: Schema-guided structured extraction."""

from app.agents.state import AgentState


def schema_extraction_node(state: AgentState) -> dict:
    """Extract structured data matching the target schema using LLM + context.

    Args:
        state: Current agent state.

    Returns:
        State update with extracted_data.
    """
    # TODO: Load schema, build prompt with context, call LLM, parse JSON
    return {"extracted_data": {}}
