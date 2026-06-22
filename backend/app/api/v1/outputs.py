"""
VIBE-CODING PROMPT — Replace all stub code below with full working implementation.

FILE: backend/app/api/v1/outputs.py
PURPOSE: Extraction Output API routes for viewing results and exporting.
PRD SECTIONS: 5.1 (Tenant Isolation), 5.2 (RBAC), 5.3 (Permission Matrix), 6.1, 7.2 (extractions table), 8.2

WHAT TO BUILD:
  - GET  /api/v1/outputs              → List extraction results for tenant/project.
  - GET  /api/v1/outputs/{id}         → Retrieve a single extraction result with evidence.
  - POST /api/v1/outputs/export      → Export extractions in requested format (json, excel, csv, etc.).

KEY REQUIREMENTS:
  - tenant_id from auth context; enforce isolation.
  - Extractions stored in 3 layers: raw, normalized, approved.
  - Each extraction record has: record_index, data (JSON), evidence (JSON), confidence, status.
  - Evidence per field includes: value, confidence, source_document, source_page, source_section, source_chunk_id, extraction_method.
  - Export applies selected OutputTemplate, generates file, uploads to MinIO, returns download URL.
  - Support formats: JSON, Excel, CSV, REST API payload, SAP/ERP templates.
  - RBAC: User can read/export own; Reviewer can update (approve/reject); Tenant Admin full access.

DATA MODELS / SCHEMAS:
  - DB Model: Extraction (id, tenant_id, job_id, layer, record_index, data, evidence, confidence, status, approved_by, approved_at, review_comments, version).
  - Pydantic: ExtractionOut, ExportRequest.

DEPENDENCIES ALREADY IN FILE:
  - fastapi (APIRouter, Depends, HTTPException, status)
  - typing.List
  - sqlalchemy.ext.asyncio.AsyncSession
  - app.db.session.get_db
  - app.schemas.output

ACCEPTANCE CRITERIA:
  [ ] List returns extractions filtered by tenant_id and optional document_id.
  [ ] Each extraction includes full evidence map per field.
  [ ] Export generates file in requested format using OutputTemplate.
  [ ] Export returns download URL from MinIO.
  [ ] NOT_FOUND policy: missing evidence returns null/NOT_FOUND, never hallucinated values.
  [ ] Audit log every export action.

TODO: Replace all stub code below with full working implementation.
"""

from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.schemas.output import ExtractionOut, ExportRequest

router = APIRouter()


@router.get("/", response_model=List[ExtractionOut])
async def list_extractions(
    skip: int = 0,
    limit: int = 100,
    document_id: int = None,
    db: AsyncSession = Depends(get_db),
) -> List[ExtractionOut]:
    """List extraction results for the current project."""
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="TODO: implement extraction list",
    )


@router.get("/{extraction_id}", response_model=ExtractionOut)
async def get_extraction(
    extraction_id: int,
    db: AsyncSession = Depends(get_db),
) -> ExtractionOut:
    """Retrieve a single extraction result by ID."""
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="TODO: implement extraction retrieval",
    )


@router.post("/export")
async def export_extractions(
    payload: ExportRequest,
    db: AsyncSession = Depends(get_db),
) -> dict:
    """Export extraction results in requested format.

    TODO: Generate file using template, return download URL.
    """
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="TODO: implement export",
    )
