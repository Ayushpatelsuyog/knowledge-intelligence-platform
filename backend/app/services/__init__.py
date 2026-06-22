"""
FILE: backend/app/services/__init__.py
PURPOSE: Business logic services package initializer. All domain business logic lives here, called by API routers.
PRD SECTION: Section 6.1 (Project Structure)

WHAT TO BUILD:
- Keep this file minimal. It marks app.services as a package.
- Optionally re-export service classes for cleaner imports elsewhere.
- Services implement CRUD, validation, orchestration, and external API calls.

KEY REQUIREMENTS:
- Every service must enforce tenant_id filtering on all queries.
- Services are called by API routers; they must not handle HTTP directly.
- Use async/await for all database and external service operations.

ACCEPTANCE CRITERIA:
- [ ] app.services is importable as a package.
- [ ] Individual services can be imported without circular dependencies.

TODO: This is a package marker. Re-export services if needed for cleaner imports.
"""
