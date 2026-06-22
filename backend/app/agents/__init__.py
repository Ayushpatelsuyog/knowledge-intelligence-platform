"""
FILE: backend/app/agents/__init__.py
PURPOSE: Package initializer for the LangGraph multi-agent extraction pipeline.

PRD SECTION REFERENCE: Section 9 - Multi-Agent Pipeline (LangGraph)

WHAT TO BUILD:
- This package contains the LangGraph state machine, shared AgentState, and all agent nodes
  that orchestrate the document extraction workflow.
- Nodes must be importable from app.agents.nodes.* and wired in app.agents.graph.

KEY REQUIREMENTS:
- All nodes operate on AgentState (TypedDict) and return partial state updates (dict).
- Every extracted field must carry evidence (value, confidence, source).
- NOT_FOUND policy: if evidence is missing, the value must be "NOT_FOUND"; never hallucinate.
- Tenant isolation must be enforced in every node using state["tenant_id"].

DATA MODELS / SCHEMAS USED:
- AgentState (see app/agents/state.py): tenant_id, job_id, schema_id, document_ids,
  documents, classifications, structures, knowledge, retrieved_chunks,
  extracted_records, ruled_records, normalized_records, validated_records,
  self_rag_score, needs_re_retrieval, final_output, evidence, errors, logs.

DEPENDENCIES (already present in package):
- langgraph, typing, app.agents.state, app.agents.nodes.*, app.agents.tools.*

ACCEPTANCE CRITERIA:
- [ ] Package imports do not fail.
- [ ] All 12 nodes + tools are importable from their respective submodules.
- [ ] graph.build_langgraph() returns a compiled StateGraph ready for invocation.

TODO: Replace all stub code below with full working implementation.
"""

"""Platform LangGraph agents package."
