"""
VIBE-CODING PROMPT — Replace all stub code below with full working implementation.

FILE: backend/app/api/v1/documents.py
PURPOSE: Document API routes for upload, parsing, and approval.
PRD SECTIONS: 5.1 (Tenant Isolation), 5.2 (RBAC), 5.3 (Permission Matrix), 6.1, 8.2

WHAT TO BUILD:
  - GET  /api/v1/documents              → List documents in KB.
  - POST /api/v1/documents              → Create document record (without file).
  - POST /api/v1/documents/upload       → Upload file to MinIO, create DB record, trigger parsing.
  - GET  /api/v1/documents/{id}         → Retrieve document by ID.
  - PUT  /api/v1/documents/{id}         → Update document metadata.
  - POST /api/v1/documents/{id}/approve → Approve or reject document (Tenant Admin).
  - DELETE /api/v1/documents/{id}      → Soft-delete a document.

KEY REQUIREMENTS:
  - tenant_id from auth context; enforce isolation.
  - File upload: stream to MinIO bucket tenant-{tenant_id}/documents/..., size limits per plan.
  - Document status lifecycle: uploaded → parsing → parsed → indexing → pending_approval → approved/rejected → failed.
  - On upload, trigger OCR + layout + table extraction pipeline (background worker).
  - Classification confidence stored in DB.
  - parsed_data stores extracted structure, text, tables, references as JSON.
  - Only Tenant Admin can approve/reject.

DATA MODELS / SCHEMAS:
  - DB Model: Document (id, tenant_id, knowledge_base_id, file_name, file_size_bytes, mime_type, storage_key, page_count, status, document_type, classification_confidence, parsed_data, metadata, approved_by, approved_at, rejection_reason).
  - Pydantic: DocumentCreate, DocumentOut, DocumentUpdate, DocumentApprove.

DEPENDENCIES ALREADY IN FILE:
  - fastapi (APIRouter, Depends, File, HTTPException, UploadFile, status)
  - typing.List
  - sqlalchemy.ext.asyncio.AsyncSession
  - app.db.session.get_db
  - app.schemas.document

ACCEPTANCE CRITERIA:
  [ ] Upload streams file to MinIO and creates DB record.
  [ ] Upload triggers background parsing/indexing job.
  [ ] List returns only documents for caller's tenant/KB.
  [ ] Approve/reject restricted to Tenant Admin.
  [ ] Reject stores rejection_reason.
  [ ] Soft-delete only; cleanup MinIO on delete (optional).

TODO: Replace all stub code below with full working implementation.
"""

from typing import List

from fastapi import APIRouter, Depends, File, HTTPException, UploadFile, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.schemas.document import (
    DocumentApprove,
    DocumentCreate,
    DocumentOut,
    DocumentUpdate,
)

router = APIRouter()


@router.get("/", response_model=List[DocumentOut])
async def list_documents(
    skip: int = 0,
    limit: int = 100,
    db: AsyncSession = Depends(get_db),
) -> List[DocumentOut]:
    """List documents for the current tenant/project."""
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="TODO: implement document list",
    )


@router.post("/", response_model=DocumentOut, status_code=status.HTTP_201_CREATED)
async def create_document(
    payload: DocumentCreate,
    db: AsyncSession = Depends(get_db),
) -> DocumentOut:
    """Create a document record (without file upload)."""
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="TODO: implement document creation",
    )


@router.post("/upload", response_model=DocumentOut)
async def upload_document(
    file: UploadFile = File(...),
    db: AsyncSession = Depends(get_db),
) -> DocumentOut:
    """Upload a file and create a document record.

    TODO: Stream to MinIO, create DB record, trigger indexing job.
    """
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="TODO: implement document upload",
    )


@router.get("/{document_id}", response_model=DocumentOut)
async def get_document(
    document_id: int,
    db: AsyncSession = Depends(get_db),
) -> DocumentOut:
    """Retrieve a document by ID."""
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="TODO: implement document retrieval",
    )


@router.put("/{document_id}", response_model=DocumentOut)
async def update_document(
    document_id: int,
    payload: DocumentUpdate,
    db: AsyncSession = Depends(get_db),
) -> DocumentOut:
    """Update a document record."""
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="TODO: implement document update",
    )


@router.post("/{document_id}/approve", response_model=DocumentOut)
async def approve_document(
    document_id: int,
    payload: DocumentApprove,
    db: AsyncSession = Depends(get_db),
) -> DocumentOut:
    """Approve or reject a document."""
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="TODO: implement document approval",
    )


@router.delete("/{document_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_document(
    document_id: int,
    db: AsyncSession = Depends(get_db),
) -> None:
    """Soft-delete a document."""
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="TODO: implement document deletion",
    )
