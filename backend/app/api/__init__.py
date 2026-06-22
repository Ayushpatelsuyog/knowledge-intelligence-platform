"""
FILE: backend/app/api/__init__.py
PURPOSE: API package initializer. No logic here, but ensures app.api is a valid Python package.
PRD SECTION: Section 6.1 (Project Structure), Section 8 (API Design)

WHAT TO BUILD:
- Keep this file minimal. It marks app.api as a package so FastAPI router imports work.
- Optionally re-export common router utilities if needed across sub-packages.

ACCEPTANCE CRITERIA:
- [ ] app.api is importable as a package.
- [ ] Does not break router imports from app.api.v1.

TODO: This is a package marker. No implementation needed unless adding shared router utilities.
"""
