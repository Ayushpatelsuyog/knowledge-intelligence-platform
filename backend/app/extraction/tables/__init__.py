"""
FILE: backend/app/extraction/tables/__init__.py
PURPOSE: Table extraction engine package with fallback cascade for PDF tables.
PRD SECTION: Section 11.3 (Table Extraction)

WHAT TO BUILD:
- Package marker for app.extraction.tables.

KEY MODULES:
- camelot_extractor.py      (Primary: Camelot for structured PDF tables)
- pdfplumber_extractor.py   (Fallback: PDFPlumber for scanned/complex tables)

ACCEPTANCE CRITERIA:
- [ ] Package is importable without errors.
- [ ] Both extractors can be imported individually.
"""
