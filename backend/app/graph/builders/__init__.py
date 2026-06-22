"""
FILE: backend/app/graph/builders/__init__.py
PURPOSE: Neo4j knowledge graph builder package. Constructs and updates graph structures from documents and standards.
PRD SECTION: Section 10.3 (Graph RAG / Neo4j)

WHAT TO BUILD:
- Package marker for app.graph.builders.

KEY MODULES:
- standard_graph.py   (Build Standard -> Part -> Clause -> Table -> Property graphs)
- document_graph.py   (Build Document -> Chunk -> Entity reference graphs)

ACCEPTANCE CRITERIA:
- [ ] Package is importable without errors.
- [ ] Both builders can be imported individually.
"""
