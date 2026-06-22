"""
FILE: backend/app/core/__init__.py
PURPOSE: Core utilities package marker for AKIP multi-tenant SaaS backend.
PRD SECTION: Section 6.1 (Project Structure)

WHAT TO BUILD:
- Package-level initialization for core utilities.
- Optionally re-export security (JWT, Argon2), exceptions (AppException hierarchy), and audit (decorator, helpers) for convenience.

KEY REQUIREMENTS:
- No heavy side-effects on import.
- Keep submodules isolated but importable.

DATA MODELS / SCHEMAS: None at package level.

DEPENDENCIES: None required.

ACCEPTANCE CRITERIA:
- [ ] File exists as valid Python package marker.
- [ ] `from app.core import security, exceptions, audit` works.

TODO: Replace all stub code below with full working implementation.
"""

"""Platform core utilities package."""
