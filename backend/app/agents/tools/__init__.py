"""
FILE: backend/app/agents/tools/__init__.py
PURPOSE: LangGraph agent search tools package. Contains 5 RAG search tool implementations.
PRD SECTION: Section 10 (Multi-RAG Architecture)

WHAT TO BUILD:
- Package marker for app.agents.tools.
- Optionally re-export all search tool functions for cleaner imports in nodes.

KEY SEARCH TOOLS IN THIS PACKAGE:
- qdrant_search.py      (Vector RAG via Qdrant)
- bm25_search.py        (Keyword RAG via BM25)
- neo4j_search.py       (Graph RAG via Neo4j)
- historical_search.py  (Historical RAG via past extractions)
- multi_hop_search.py   (Multi-Hop RAG for reference resolution)

ACCEPTANCE CRITERIA:
- [ ] Package is importable without errors.
- [ ] All 5 search tools can be imported individually.

TODO: Add re-exports if needed for cleaner node imports.
"""
