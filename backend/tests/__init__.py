"""
FILE: backend/tests/__init__.py
PURPOSE: Backend test suite package initializer. Contains unit and integration tests for the Platform backend.
PRD SECTION: Section 6.1 (Project Structure - tests/), Section 16 (Acceptance Criteria)

WHAT TO BUILD:
- Package marker for tests/ directory.
- This package contains:
  - tests/unit/       : Fast, isolated unit tests with mocked dependencies.
  - tests/integration/: End-to-end API tests with test database.
  - tests/conftest.py : Shared pytest fixtures (test DB, async client, auth headers).

KEY REQUIREMENTS:
- All tests must use async-compatible pytest fixtures (pytest-asyncio).
- Test database should use SQLite in-memory or a dedicated test MySQL database.
- External services (Redis, RabbitMQ, Qdrant, Neo4j, MinIO, LLM) must be mocked in unit tests.
- Integration tests verify HTTP status codes, response shapes, and tenant isolation.

ACCEPTANCE CRITERIA:
- [ ] `pytest` runs all tests without errors.
- [ ] `pytest tests/unit/` runs only unit tests.
- [ ] `pytest tests/integration/` runs only integration tests.
- [ ] Coverage reports can be generated.

TODO: This is a package marker. No logic needed.
"""
