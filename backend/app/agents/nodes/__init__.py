"""
FILE: backend/app/agents/nodes/__init__.py
PURPOSE: LangGraph agent nodes package. Contains all 12 agent node implementations for the extraction pipeline.
PRD SECTION: Section 9.3 (Agent Architecture)

WHAT TO BUILD:
- Package marker for app.agents.nodes.
- Optionally re-export all node functions for cleaner imports in graph.py.

KEY AGENT NODES IN THIS PACKAGE:
- classification_node.py      (Agent 1: Document Classification)
- structure_extraction_node.py (Agent 2: Structure Extraction)
- knowledge_resolution_node.py  (Agent 3: Knowledge Resolution)
- retrieval_node.py             (Agent 4: Retrieval)
- schema_extraction_node.py     (Agent 5: Schema Extraction)
- rule_execution_node.py        (Agent 6: Rule Execution)
- normalization_node.py         (Agent 7: Normalization)
- validation_node.py            (Agent 8: Validation)
- self_rag_node.py              (Agent 9: Self-RAG)
- corrective_rag_node.py        (Agent 10: Corrective-RAG)
- evidence_node.py              (Agent 11: Evidence)
- output_node.py                (Agent 12: Output)

ACCEPTANCE CRITERIA:
- [ ] Package is importable without errors.
- [ ] All 12 node modules can be imported individually.
- [ ] No circular import issues with app.agents.graph.

TODO: Add re-exports if needed for cleaner graph.py imports.
"""
