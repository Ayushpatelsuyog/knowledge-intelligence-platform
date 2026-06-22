"""
FILE: backend/app/schemas/document.py
PURPOSE: Document request/response Pydantic schemas for AKIP file ingestion pipeline.
PRD SECTION: Section 7.2 (Core Tables - documents), Section 11.1 (Ingestion Pipeline)

WHAT TO BUILD:
- `DocumentBase`: filename, original_name, mime_type, status, metadata_json, page_count, document_type, classification_confidence, parsed_data.
- `DocumentCreate`: inherits DocumentBase + tenant_id + project_id + knowledge_base_id + storage_path.
- `DocumentUpdate`: optional status, metadata_json, parsed_data.
- `DocumentApprove`: approved (bool) + comment (optional).
- `DocumentOut`: id, tenant_id, project_id, knowledge_base_id, storage_path, created_at, updated_at, created_by, is_deleted + DocumentBase fields.
- `DocumentStatus` enum: uploaded, parsing, parsed, indexing, pending_approval, approved, rejected, failed.
- `DocumentType` enum: tender, datasheet, standard, drawing, specification, manual, catalog, other.

KEY REQUIREMENTS:
- File stored in MinIO at `tenant-{tenant_id}/documents/{kb_id}/{doc_id}/{filename}`.
- Documents must pass admin approval before being indexed into Qdrant/Neo4j.
- parsed_data stores extracted structure, text, tables, references as JSON.
- metadata stores custom document metadata as JSON.
- `model_config = {"from_attributes": True}` on output schema.

DATA MODELS / SCHEMAS:
- DocumentBase, DocumentCreate, DocumentUpdate, DocumentApprove, DocumentOut

DEPENDENCIES: datetime, typing, pydantic (BaseModel, Field)

ACCEPTANCE CRITERIA:
- [ ] DocumentBase validates filename, original_name, mime_type.
- [ ] DocumentCreate requires tenant_id, project_id, storage_path.
- [ ] DocumentApprove requires boolean approved.
- [ ] DocumentOut includes all audit fields and soft-delete flag.
- [ ] Status and document type enums match PRD exactly.
- [ ] Output schema supports ORM serialization.

TODO: Replace all stub code below with full working implementation.
"""

"""Document Pydantic schemas."""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


class DocumentBase(BaseModel):
    """Base document schema."""

    filename: str = Field(..., max_length=512, description="Stored filename")
    original_name: str = Field(..., max_length=512, description="Original upload name")
    mime_type: str = Field(..., max_length=128, description="MIME type")
    status: str = Field(default="uploaded", description="Document status")
    metadata_json: Optional[dict] = Field(None, description="Additional metadata")


class DocumentCreate(DocumentBase):
    """Schema for creating a document record."""

    tenant_id: int = Field(..., description="Tenant ID")
    project_id: int = Field(..., description="Project ID")
    knowledge_base_id: Optional[int] = Field(None, description="KB ID")
    storage_path: str = Field(..., max_length=1024, description="MinIO storage path")


class DocumentUpdate(BaseModel):
    """Schema for updating a document."""

    status: Optional[str] = None
    metadata_json: Optional[dict] = None


class DocumentApprove(BaseModel):
    """Schema for approving or rejecting a document."""

    approved: bool = Field(..., description="Approval decision")
    comment: Optional[str] = Field(None, description="Review comment")


class DocumentOut(DocumentBase):
    """Document output schema."""

    id: int = Field(..., description="Document ID")
    tenant_id: int = Field(..., description="Tenant ID")
    project_id: int = Field(..., description="Project ID")
    knowledge_base_id: Optional[int] = Field(None, description="KB ID")
    storage_path: str = Field(..., description="Storage path")
    created_at: datetime = Field(..., description="Creation timestamp")
    updated_at: datetime = Field(..., description="Last update timestamp")
    created_by: Optional[int] = Field(None, description="Uploader ID")
    is_deleted: bool = Field(default=False, description="Soft delete flag")

    model_config = {"from_attributes": True}
