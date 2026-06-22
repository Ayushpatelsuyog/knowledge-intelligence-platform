"""
FILE: backend/tests/unit/__init__.py
PURPOSE: Unit test package. Tests individual functions, services, and utilities in isolation.
PRD SECTION: Section 15 (Implementation Roadmap), Section 16 (Acceptance Criteria)

WHAT TO BUILD:
- Package marker for tests.unit.
- Unit tests mock external dependencies (DB, Redis, RabbitMQ, Qdrant, Neo4j, MinIO, LLM).

KEY TEST AREAS:
- Security: password hashing, JWT creation/verification
- Services: CRUD logic, tenant isolation, validation
- Utils: exporters, validators
- Schemas: Pydantic model validation
- Agents: individual node logic with mocked LLM/RAG

ACCEPTANCE CRITERIA:
- [ ] Package is importable without errors.
- [ ] Tests run fast (no real external services).
- [ ] Mocks are properly set up and torn down.
- [ ] Coverage targets: services >80%, core >90%.
"""
