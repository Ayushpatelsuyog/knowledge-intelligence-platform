"""
FILE: backend/tests/integration/__init__.py
PURPOSE: Integration test package. Tests full API flows with real (or test) database connections.
PRD SECTION: Section 15 (Implementation Roadmap), Section 16 (Acceptance Criteria)

WHAT TO BUILD:
- Package marker for tests.integration.
- Integration tests should spin up the test database, run full request flows, and assert end-to-end behavior.

KEY TEST AREAS:
- Tenant CRUD flows
- Auth login/logout/refresh flows
- Document upload -> parse -> extraction pipeline
- Multi-tenant isolation verification
- Role-based access control enforcement

ACCEPTANCE CRITERIA:
- [ ] Package is importable without errors.
- [ ] Each test uses a fresh test database transaction.
- [ ] Tests verify HTTP status codes and response shapes.
- [ ] No test leaves data behind (rollback or cleanup).
"""
