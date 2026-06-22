"""
VIBE-CODING PROMPT — Replace all stub code below with full working implementation.

FILE: backend/app/services/extraction_service.py
PURPOSE: Extraction orchestration service that drives the full multi-agent pipeline.
PRD SECTIONS: 4.1 (High-Level Flow), 7.2 (extractions table), 9 (Multi-Agent Pipeline), 10 (RAG Architecture)

WHAT TO BUILD:
  - run_pipeline(db, document, schema, job) → Run the full extraction pipeline end-to-end.
  - run_ocr(document) → Run OCR (Gemini Vision primary, PaddleOCR fallback, Tesseract fallback).
  - analyze_layout(document) → Detect sections, headers, tables, images.
  - extract_tables(document) → Extract tables using Camelot (primary) / PDFPlumber (fallback).
  - classify_document(text) → Classify document type (tender, datasheet, standard, drawing, specification, manual, catalog, other).
  - retrieve_context(query, tenant_id) → Combine vector (Qdrant), keyword (BM25), graph (Neo4j), historical, and multi-hop RAG.
  - execute_rules(data, project_id) → Apply business rules to extracted data.
  - normalize_data(data, schema) → Apply mappings to normalize values.
  - validate_data(data, schema) → Check missing values, conflicts, KB contradictions, range violations.
  - generate_evidence(data, document) → Generate source references for every field.

KEY REQUIREMENTS:
  - Pipeline must be async and support background execution via RabbitMQ worker.
  - NOT_FOUND policy: if evidence missing, return NOT_FOUND, never hallucinate.
  - Evidence per field: value, confidence, source_document, source_page, source_section, source_chunk_id, extraction_method.
  - Multi-RAG retrieval: vector_top_k, bm25_top_k, graph_hops, enable_historical, enable_multi_hop from job config.
  - Self-RAG + Corrective-RAG loops: validate confidence per field, re-retrieve if below threshold.
  - Store 3-layer extraction: raw → normalized → approved.
  - Tenant isolation in all RAG queries (Qdrant payload filter, Neo4j tenant label).
  - Max 7 documents, max 1000 pages per job.

DATA MODELS / SCHEMAS:
  - DB Models: Document, Extraction, Job, Schema.
  - AgentState typed dict (see PRD Section 9.1).

DEPENDENCIES ALREADY IN FILE:
  - typing.Any, typing.Optional
  - sqlalchemy.ext.asyncio.AsyncSession
  - app.db.models (Document, Extraction, Job, Schema)

ACCEPTANCE CRITERIA:
  [ ] Pipeline completes end-to-end: OCR → layout → tables → classify → RAG → extract → rules → normalize → validate → evidence → output.
  [ ] NOT_FOUND returned when evidence is missing (no hallucination).
  [ ] Evidence coverage is 100% for every extracted field.
  [ ] Self-RAG re-runs retrieval for fields with confidence below threshold.
  [ ] All RAG retrievals include tenant_id filter.
  [ ] Extraction results stored in 3 layers (raw, normalized, approved).

TODO: Replace all stub code below with full working implementation.
"""

from typing import Any, Optional

from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models import Document, Extraction, Job, Schema


class ExtractionService:
    """Service that orchestrates the full extraction pipeline.

    Pipeline stages:
    1. OCR / Layout analysis
    2. Table extraction
    3. Classification
    4. RAG retrieval
    5. Schema extraction
    6. Rule execution
    7. Normalization & validation
    8. Self-RAG / Corrective RAG
    9. Evidence generation
    10. Output formatting
    """

    async def run_pipeline(
        self,
        db: AsyncSession,
        document: Document,
        schema: Schema,
        job: Optional[Job] = None,
    ) -> Extraction:
        """Run the full extraction pipeline for a document.

        TODO: Implement pipeline stages with LangGraph.
        """
        raise NotImplementedError("TODO: implement extraction pipeline")

    async def run_ocr(self, document: Document) -> str:
        """Run OCR on the document.

        TODO: Select OCR provider and return text.
        """
        raise NotImplementedError("TODO")

    async def analyze_layout(self, document: Document) -> dict:
        """Analyze document layout.

        TODO: Detect sections, headers, tables, images.
        """
        raise NotImplementedError("TODO")

    async def extract_tables(self, document: Document) -> list:
        """Extract tables from the document.

        TODO: Use camelot / pdfplumber.
        """
        raise NotImplementedError("TODO")

    async def classify_document(self, text: str) -> str:
        """Classify document type.

        TODO: Use LLM or classifier model.
        """
        raise NotImplementedError("TODO")

    async def retrieve_context(self, query: str, tenant_id: int) -> list:
        """Retrieve relevant context from RAG stores.

        TODO: Combine vector, keyword, graph, historical retrievers.
        """
        raise NotImplementedError("TODO")

    async def execute_rules(self, data: dict, project_id: int) -> dict:
        """Execute business rules on extracted data."""
        raise NotImplementedError("TODO")

    async def normalize_data(self, data: dict, schema: Schema) -> dict:
        """Normalize extracted data to schema."""
        raise NotImplementedError("TODO")

    async def validate_data(self, data: dict, schema: Schema) -> dict:
        """Validate extracted data against schema."""
        raise NotImplementedError("TODO")

    async def generate_evidence(self, data: dict, document: Document) -> list:
        """Generate evidence links for extracted fields."""
        raise NotImplementedError("TODO")


extraction_service = ExtractionService()
