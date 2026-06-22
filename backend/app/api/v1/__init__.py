"""
FILE: backend/app/api/v1/__init__.py
PURPOSE: API v1 package initializer. Aggregates all v1 routers for inclusion in the main FastAPI app.
PRD SECTION: Section 6.1 (Project Structure), Section 8.2 (Core CRUD Endpoints)

WHAT TO BUILD:
- Import all v1 API routers from individual endpoint modules.
- Optionally export a combined router list so main.py can iterate and include them.
- Keep this file as a clean aggregation point for all /api/v1 routes.

DEPENDENCIES:
- All app.api.v1.* router modules (auth, tenants, users, projects, knowledge_bases, documents, schemas, rules, mappings, output_templates, jobs, outputs, review, audit_logs)

ACCEPTANCE CRITERIA:
- [ ] All v1 routers are importable from this package.
- [ ] main.py can import and mount routers without errors.
- [ ] No circular import issues.

TODO: This is a package aggregator. No logic needed unless creating a combined router list.
"""
