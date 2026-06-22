"""
VIBE-CODING PROMPT — Replace all stub code below with full working implementation.

FILE: backend/app/services/document_service.py
PURPOSE: Document business logic service for CRUD, upload, parsing, and approval.
PRD SECTIONS: 5.1 (Tenant Isolation), 5.2 (RBAC), 7.2 (documents table)

WHAT TO BUILD:
  - get_document(db, document_id) → Retrieve document by ID.
  - list_documents(db, tenant_id, project_id, skip, limit) → List documents for a project.
  - create_document(db, payload) → Create a document record (without file).
  - upload_document(db, file, tenant_id, project_id) → Stream file to MinIO, create DB record, queue parsing.
  - update_document(db, document_id, payload) → Update document metadata.
  - approve_document(db, document_id, payload) → Approve or reject document.
  - delete_document(db, document_id) → Soft-delete a document.

KEY REQUIREMENTS:
  - tenant_id must be present in all queries.
  - File upload: stream to MinIO bucket `tenant-{tenant_id}/documents/...`; enforce size limits per plan.
  - Document status lifecycle: uploaded → parsing → parsed → indexing → pending_approval → approved/rejected → failed.
  - On upload, queue OCR + layout + table extraction pipeline (background worker via RabbitMQ).
  - parsed_data stores extracted structure, text, tables, references as JSON.
  - classification_confidence is float 0-1.
  - document_type enum: tender, datasheet, standard, drawing, specification, manual, catalog, other.
  - Only Tenant Admin can approve/reject; store approved_by, approved_at, rejection_reason.
  - Soft-delete only; optionally clean up MinIO on delete.

DATA MODELS / SCHEMAS:
  - DB Model: Document (id, tenant_id, knowledge_base_id, file_name, file_size_bytes, mime_type, storage_key, page_count, status, document_type, classification_confidence, parsed_data, metadata, approved_by, approved_at, rejection_reason).
  - Pydantic: DocumentCreate, DocumentUpdate, DocumentApprove.

DEPENDENCIES ALREADY IN FILE:
  - typing.List, typing.Optional
  - fastapi.UploadFile
  - sqlalchemy.ext.asyncio.AsyncSession
  - app.db.models.Document
  - app.schemas.document

ACCEPTANCE CRITERIA:
  [ ] upload_document streams to MinIO and creates DB record atomically.
  [ ] upload_document queues background parsing job.
  [ ] list_documents filters by tenant_id + is_deleted=false.
  [ ] approve_document restricted to Tenant Admin.
  [ ] update_document allows metadata changes without re-triggering parsing.
  [ ] All methods use async SQLAlchemy queries.

TODO: Replace all stub code below with full working implementation.
"""

from typing import List, Optional

from fastapi import UploadFile
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models import Document
from app.schemas.document import DocumentApprove, DocumentCreate, DocumentUpdate


class DocumentService:
    """Service for document CRUD, upload, and approval."""

    async def get_document(self, db: AsyncSession, document_id: int) -> Optional[Document]:
        """Retrieve document by ID."""
        raise NotImplementedError("TODO")

    async def list_documents(
        self, db: AsyncSession, tenant_id: int, project_id: int, skip: int = 0, limit: int = 100
    ) -> List[Document]:
        """List documents for a project."""
        raise NotImplementedError("TODO")

    async def create_document(self, db: AsyncSession, payload: DocumentCreate) -> Document:
        """Create a document record."""
        raise NotImplementedError("TODO")

    async def upload_document(
        self, db: AsyncSession, file: UploadFile, tenant_id: int, project_id: int
    ) -> Document:
        """Upload file to MinIO and create DB record.

        TODO: Stream file to MinIO, create record, queue indexing job.
        """
        raise NotImplementedError("TODO")

    async def update_document(
        self, db: AsyncSession, document_id: int, payload: DocumentUpdate
    ) -> Document:
        """Update document details."""
        raise NotImplementedError("TODO")

    async def approve_document(
        self, db: AsyncSession, document_id: int, payload: DocumentApprove
    ) -> Document:
        """Approve or reject a document."""
        raise NotImplementedError("TODO")

    async def delete_document(self, db: AsyncSession, document_id: int) -> None:
        """Soft-delete a document."""
        raise NotImplementedError("TODO")


document_service = DocumentService()
