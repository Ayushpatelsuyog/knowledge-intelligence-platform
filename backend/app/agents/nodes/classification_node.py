"""
FILE: backend/app/agents/nodes/classification_node.py
PURPOSE: LangGraph node that classifies each uploaded document by type.

PRD SECTION REFERENCE: Section 9.3 - Agent #1: Document Classification Agent

WHAT TO BUILD:
- Accept AgentState and classify each document in state["documents"].
- Use an LLM (Gemma 4 31B or configured via env) with a prompt that maps document text/layout
  to one of: tender, datasheet, standard, drawing, specification, unknown.
- Return classification result per document with confidence score.

KEY REQUIREMENTS:
- Output must populate state["classifications"] as List[dict] with keys:
  document_id, document_type, confidence, reasoning.
- If classification confidence is below a threshold (e.g., 0.7), log a warning and set type to "unknown".
- Must respect tenant isolation; do not leak cross-tenant document content.
- NOT_FOUND policy does not apply here (classification is auxiliary), but low confidence must be flagged.

DATA MODELS / SCHEMAS USED:
- AgentState fields: documents, classifications, logs, errors.
- documents item schema: {id, content, page_count, file_name, ocr_text, layout_summary}

DEPENDENCIES (already in file):
- app.agents.state.AgentState

ACCEPTANCE CRITERIA:
- [ ] Returns a dict update with "classifications" list.
- [ ] Each classification includes document_id, document_type, confidence, reasoning.
- [ ] Logs are appended via state["logs"] (Annotated append).
- [ ] Uses LLM call with retry and timeout handling.
- [ ] Gracefully handles empty documents list.

TODO: Replace all stub code below with full working implementation.
"""

"""LangGraph node: Document classification."""

from app.agents.state import AgentState


def classification_node(state: AgentState) -> dict:
    """Classify document type using LLM or classifier.

    Args:
        state: Current agent state.

    Returns:
        State update with document_type.
    """
    # TODO: Implement classification logic using LLM
    return {"document_type": "unknown"}
