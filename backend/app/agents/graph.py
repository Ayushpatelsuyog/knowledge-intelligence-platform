"""
FILE: backend/app/agents/graph.py
PURPOSE: Build and compile the LangGraph StateGraph for the multi-agent extraction pipeline.

PRD SECTION REFERENCE: Section 9.2 - Agent Graph Flow, Section 9.3 - Agent Definitions

WHAT TO BUILD:
- Define build_langgraph() that constructs a StateGraph(AgentState).
- Wire all 12 nodes in the exact order from PRD Section 9.2:
  classify -> extract_structure -> resolve_knowledge -> retrieve -> extract_schema ->
  execute_rules -> normalize -> validate -> self_rag -> corrective_rag -> evidence -> output
- Add a conditional edge after self_rag: if needs_re_retrieval is True, loop back to retrieve;
  otherwise proceed to evidence.
- Use add_conditional_edges for the self_rag -> {corrective_rag | evidence} branch.

KEY REQUIREMENTS:
- Entry point: classify.
- Conditional logic after self_rag based on state["needs_re_retrieval"] (bool).
- Corrective-RAG node must refine query and return to retrieve for another pass.
- All nodes must receive and return partial AgentState dicts.
- Evidence framework: evidence node runs only after confidence is accepted.

DATA MODELS / SCHEMAS USED:
- AgentState (app/agents/state.py)
- Node signatures: def node_name(state: AgentState) -> dict

DEPENDENCIES (already in file):
- langgraph.graph.StateGraph, app.agents.state.AgentState
- All node modules under app.agents.nodes.*

ACCEPTANCE CRITERIA:
- [ ] Graph compiles successfully and returns a Runnable.
- [ ] All 12 nodes are registered with correct names.
- [ ] Conditional edge from self_rag loops to retrieve when needs_re_retrieval=True.
- [ ] No unreachable nodes or cycles besides the intended self_rag->retrieve loop.
- [ ] graph.invoke(state) can be called with an initial AgentState dict.

TODO: Replace all stub code below with full working implementation.
"""

"""LangGraph builder for Platform extraction pipeline."""

from typing import Any

from langgraph.graph import StateGraph

from app.agents.state import AgentState


def build_langgraph() -> Any:
    """Build and compile the Platform extraction LangGraph.

    Nodes:
    - classification_node
    - structure_extraction_node
    - knowledge_resolution_node
    - retrieval_node
    - schema_extraction_node
    - rule_execution_node
    - normalization_node
    - validation_node
    - self_rag_node
    - corrective_rag_node
    - evidence_node
    - output_node

    Returns:
        Compiled LangGraph state machine.
    """
    # TODO: Import all node functions and wire graph
    from app.agents.nodes.classification_node import classification_node
    from app.agents.nodes.structure_extraction_node import structure_extraction_node
    from app.agents.nodes.knowledge_resolution_node import knowledge_resolution_node
    from app.agents.nodes.retrieval_node import retrieval_node
    from app.agents.nodes.schema_extraction_node import schema_extraction_node
    from app.agents.nodes.rule_execution_node import rule_execution_node
    from app.agents.nodes.normalization_node import normalization_node
    from app.agents.nodes.validation_node import validation_node
    from app.agents.nodes.self_rag_node import self_rag_node
    from app.agents.nodes.corrective_rag_node import corrective_rag_node
    from app.agents.nodes.evidence_node import evidence_node
    from app.agents.nodes.output_node import output_node

    builder = StateGraph(AgentState)

    # Add nodes
    builder.add_node("classify", classification_node)
    builder.add_node("extract_structure", structure_extraction_node)
    builder.add_node("resolve_knowledge", knowledge_resolution_node)
    builder.add_node("retrieve", retrieval_node)
    builder.add_node("extract_schema", schema_extraction_node)
    builder.add_node("execute_rules", rule_execution_node)
    builder.add_node("normalize", normalization_node)
    builder.add_node("validate", validation_node)
    builder.add_node("self_rag", self_rag_node)
    builder.add_node("corrective_rag", corrective_rag_node)
    builder.add_node("evidence", evidence_node)
    builder.add_node("output", output_node)

    # Define edges
    builder.set_entry_point("classify")
    builder.add_edge("classify", "extract_structure")
    builder.add_edge("extract_structure", "resolve_knowledge")
    builder.add_edge("resolve_knowledge", "retrieve")
    builder.add_edge("retrieve", "extract_schema")
    builder.add_edge("extract_schema", "execute_rules")
    builder.add_edge("execute_rules", "normalize")
    builder.add_edge("normalize", "validate")
    builder.add_edge("validate", "self_rag")
    builder.add_edge("self_rag", "corrective_rag")
    builder.add_edge("corrective_rag", "evidence")
    builder.add_edge("evidence", "output")
    builder.add_edge("output", "__end__")

    return builder.compile()
