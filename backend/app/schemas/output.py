"""
FILE: backend/app/schemas/output.py
PURPOSE: Extraction result and export request/response Pydantic schemas for AKIP evidence framework.
PRD SECTION: Section 7.2 (Core Tables - extractions), Section 4 (Core Architecture - Evidence Framework), Section 8.2 (Outputs/Review Endpoints)

WHAT TO BUILD:
- `Evidence`: field, page, bbox (list), text_snippet, confidence (0-1), source_document_id, source_chunk_id.
- `ExtractionRecord`: single extracted record with record_index, data (dict), evidence (list[Evidence]), confidence, status.
- `ExtractionOut`: id, tenant_id, job_id, project_id, document_id, schema_id, layer (raw/normalized/approved), record_index, data, evidence, confidence, status, review_comment, reviewed_by, reviewed_at, version, created_at, updated_at.
- `ExportRequest`: extraction_ids, format_type, template_id, options.
- `ExtractionStatusEnum`: pending, validated, approved, rejected.
- `ExtractionLayerEnum`: raw, normalized, approved.

KEY REQUIREMENTS:
- Every extracted field MUST have evidence (source reference) per PRD North Star.
- Evidence links values to source document, page, section, chunk text.
- 3-layer storage: raw (agent output), normalized (after rules/mappings), approved (after human review).
- NOT_FOUND policy: if evidence missing, value must be "NOT_FOUND", never hallucinated.
- Export supports JSON, Excel, CSV, REST API per output template.
- `model_config = {"from_attributes": True}` on output schema.

DATA MODELS / SCHEMAS:
- Evidence, ExtractionRecord, ExtractionOut, ExportRequest

DEPENDENCIES: datetime, typing, pydantic (BaseModel, Field)

ACCEPTANCE CRITERIA:
- [ ] Evidence validates field and confidence (0-1).
- [ ] ExtractionOut includes layer, record_index, version, all audit fields.
- [ ] ExportRequest validates extraction_ids and format_type.
- [ ] Layer and status enums match PRD exactly.
- [ ] NOT_FOUND values are allowed and not rejected by validation.
- [ ] Output schema supports ORM serialization.

TODO: Replace all stub code below with full working implementation.
"""

"""Output / Extraction result Pydantic schemas."""

from datetime import datetime
from typing import Any, Optional

from pydantic import BaseModel, Field


class Evidence(BaseModel):
    """Evidence linking extracted data to source."""

    field: str = Field(..., description="Field name")
    page: Optional[int] = Field(None, description="Source page number")
    bbox: Optional[list] = Field(None, description="Bounding box coordinates")
    text_snippet: Optional[str] = Field(None, description="Source text snippet")
    confidence: float = Field(default=0.0, ge=0.0, le=1.0, description="Confidence score")


class ExtractionOut(BaseModel):
    """Extraction result output schema."""

    id: int = Field(..., description="Extraction ID")
    tenant_id: int = Field(..., description="Tenant ID")
    project_id: int = Field(..., description="Project ID")
    document_id: int = Field(..., description="Document ID")
    schema_id: int = Field(..., description="Schema ID")
    job_id: Optional[int] = Field(None, description="Job ID")
    data: dict = Field(..., description="Extracted data")
    confidence: float = Field(..., description="Overall confidence")
    status: str = Field(..., description="Review status")
    evidence: Optional[list[Evidence]] = Field(None, description="Evidence list")
    review_comment: Optional[str] = Field(None, description="Review comment")
    reviewed_by: Optional[int] = Field(None, description="Reviewer ID")
    reviewed_at: Optional[datetime] = Field(None, description="Review timestamp")
    created_at: datetime = Field(..., description="Creation timestamp")
    updated_at: datetime = Field(..., description="Last update timestamp")

    model_config = {"from_attributes": True}


class ExportRequest(BaseModel):
    """Request schema for exporting extraction results."""

    extraction_ids: list[int] = Field(..., description="List of extraction IDs to export")
    format_type: str = Field(default="json", description="Export format")
    template_id: Optional[int] = Field(None, description="Output template ID")
    options: Optional[dict] = Field(None, description="Export options")
