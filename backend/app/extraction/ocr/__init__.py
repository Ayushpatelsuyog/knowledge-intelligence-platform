"""
FILE: backend/app/extraction/ocr/__init__.py
PURPOSE: OCR engine package with fallback cascade for document text extraction.
PRD SECTION: Section 11.2 (OCR Layer)

WHAT TO BUILD:
- Package marker for app.extraction.ocr.

KEY MODULES:
- gemini_ocr.py     (Primary: Gemini Vision for complex drawings/scanned PDFs)
- paddle_ocr.py     (Fallback 1: PaddleOCR for mixed-language docs)
- tesseract_ocr.py  (Fallback 2: Tesseract for simple text PDFs)

ACCEPTANCE CRITERIA:
- [ ] Package is importable without errors.
- [ ] All 3 OCR engines can be imported individually.
"""
