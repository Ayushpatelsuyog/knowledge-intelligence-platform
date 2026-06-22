"""
FILE: backend/app/extraction/__init__.py
PURPOSE: Package initializer for the Document Intelligence Engine (OCR, layout, tables, pipeline).

PRD SECTION REFERENCE: Section 11 - Document Intelligence Engine

WHAT TO BUILD:
- This package contains the ingestion pipeline orchestrator, OCR providers, table extractors,
  and layout analyzer that transform uploaded documents into structured chunks ready for indexing.

KEY REQUIREMENTS:
- OCR fallback order: Gemini Vision (primary) -> PaddleOCR (fallback) -> Tesseract (fallback).
- Table extraction fallback order: Camelot (primary) -> PDFPlumber (fallback) -> Gemini Vision (last resort).
- All extracted data must include tenant_id, document_id, page_number, bounding boxes, and content_type.
- Evidence framework: every chunk must be traceable to source document and page.

DATA MODELS / SCHEMAS USED:
- Document model (PRD 7.3): id, tenant_id, knowledge_base_id, file_name, file_path, status, page_count, ocr_text.
- Chunk schema (PRD 7.3 / 10.1): tenant_id, document_id, knowledge_base_id, content_type, content, page_number, section, metadata.

DEPENDENCIES (already present in package):
- app.extraction.pipeline.ExtractionPipeline
- app.extraction.ocr.gemini_ocr, paddle_ocr, tesseract_ocr
- app.extraction.tables.camelot_extractor, pdfplumber_extractor
- app.extraction.layout.layout_analyzer

ACCEPTANCE CRITERIA:
- [ ] Package imports do not fail.
- [ ] ExtractionPipeline.run() is importable and callable.
- [ ] OCR and table extractors are importable from their submodules.

TODO: Replace all stub code below with full working implementation.
"""

"""Platform extraction pipeline package."
