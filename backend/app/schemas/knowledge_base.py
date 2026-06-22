"""
FILE: backend/app/schemas/knowledge_base.py
PURPOSE: Knowledge Base request/response Pydantic schemas for AKIP document collections.
PRD SECTION: Section 7.2 (Core Tables - knowledge_bases), Section 11.1 (Ingestion Pipeline)

WHAT TO BUILD:
- `KBBase`: name, description, status, embedding_model, graph_status, settings (JSON).
- `KBCreate`: inherits KBBase + tenant_id + project_id.
- `KBUpdate`: optional name, description, status, settings.
- `KBApprove`: approved (bool) + comment (optional).
- `KBOut`: id, tenant_id, project_id, created_at, updated_at, created_by, approved_by, approved_at + KBBase fields.
- `KBStatus` enum: draft, pending_approval, approved, archived.
- `KBGraphStatus` enum: not_built, building, ready, failed.

KEY REQUIREMENTS:
- KBs require admin approval before documents are indexed into Qdrant/Neo4j.
- Status transitions: draft -> pending_approval -> approved/archived.
- Settings JSON stores chunk size, overlap, etc.
- `model_config = {"from_attributes": True}` on output schema.

DATA MODELS / SCHEMAS:
- KBBase, KBCreate, KBUpdate, KBApprove, KBOut

DEPENDENCIES: datetime, typing, pydantic (BaseModel, Field)

ACCEPTANCE CRITERIA:
- [ ] KBBase validates name presence.
- [ ] KBCreate requires tenant_id and project_id.
- [ ] KBApprove requires boolean approved field.
- [ ] KBOut includes all audit fields and approval timestamps.
- [ ] Status and graph status enums match PRD exactly.
- [ ] Output schema supports ORM serialization.

TODO: Replace all stub code below with full working implementation.
"""

"""Knowledge Base Pydantic schemas."""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


class KBBase(BaseModel):
    """Base knowledge base schema."""

    name: str = Field(..., max_length=255, description="Knowledge base name")
    description: Optional[str] = Field(None, description="Knowledge base description")
    status: str = Field(default="draft", description="Approval status")


class KBCreate(KBBase):
    """Schema for creating a new knowledge base."""

    tenant_id: int = Field(..., description="Tenant ID")
    project_id: int = Field(..., description="Project ID")


class KBUpdate(BaseModel):
    """Schema for updating a knowledge base."""

    name: Optional[str] = Field(None, max_length=255)
    description: Optional[str] = None
    status: Optional[str] = None


class KBApprove(BaseModel):
    """Schema for approving/rejecting a knowledge base."""

    approved: bool = Field(..., description="Approval decision")
    comment: Optional[str] = Field(None, description="Review comment")


class KBOut(KBBase):
    """Knowledge base output schema."""

    id: int = Field(..., description="Knowledge base ID")
    tenant_id: int = Field(..., description="Tenant ID")
    project_id: int = Field(..., description="Project ID")
    created_at: datetime = Field(..., description="Creation timestamp")
    updated_at: datetime = Field(..., description="Last update timestamp")
    created_by: Optional[int] = Field(None, description="Creator user ID")

    model_config = {"from_attributes": True}
