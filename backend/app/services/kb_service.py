"""
VIBE-CODING PROMPT — Replace all stub code below with full working implementation.

FILE: backend/app/services/kb_service.py
PURPOSE: Knowledge Base business logic service for CRUD and approval workflow.
PRD SECTIONS: 5.1 (Tenant Isolation), 5.2 (RBAC), 7.2 (knowledge_bases table)

WHAT TO BUILD:
  - get_kb(db, kb_id) → Retrieve KB by ID.
  - list_kbs(db, tenant_id, project_id, skip, limit) → List KBs for a project.
  - create_kb(db, payload) → Create a new KB with status=draft.
  - update_kb(db, kb_id, payload) → Update KB details.
  - approve_kb(db, kb_id, payload) → Approve or reject KB.
  - delete_kb(db, kb_id) → Soft-delete a KB.

KEY REQUIREMENTS:
  - tenant_id must be present in all queries.
  - Status lifecycle: draft → pending_approval → approved → archived.
  - On approval: set status=approved, approved_by, approved_at; trigger Qdrant indexing and Neo4j graph build via background job (RabbitMQ).
  - On reject: keep status or revert to draft.
  - embedding_model defaults from app.config.
  - graph_status enum: not_built, building, ready, failed.
  - Settings JSON stores chunk size, overlap, etc.
  - Soft-delete only.
  - Audit log all approval/rejection events.

DATA MODELS / SCHEMAS:
  - DB Model: KnowledgeBase (id, tenant_id, project_id, name, description, status, embedding_model, graph_status, settings, approved_by, approved_at).
  - Pydantic: KBCreate, KBUpdate, KBApprove.

DEPENDENCIES ALREADY IN FILE:
  - typing.List, typing.Optional
  - sqlalchemy.ext.asyncio.AsyncSession
  - app.db.models.KnowledgeBase
  - app.schemas.knowledge_base

ACCEPTANCE CRITERIA:
  [ ] get_kb returns None if KB not found or cross-tenant.
  [ ] create_kb sets status=draft and tracks created_by.
  [ ] approve_kb transitions status and queues indexing job.
  [ ] reject_kb stores reason and reverts to draft.
  [ ] list_kbs filters by tenant_id + is_deleted=false.
  [ ] All methods use async SQLAlchemy queries.

TODO: Replace all stub code below with full working implementation.
"""

from typing import List, Optional

from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models import KnowledgeBase
from app.schemas.knowledge_base import KBApprove, KBCreate, KBUpdate


class KBService:
    """Service for knowledge base CRUD and approval."""

    async def get_kb(self, db: AsyncSession, kb_id: int) -> Optional[KnowledgeBase]:
        """Retrieve KB by ID."""
        raise NotImplementedError("TODO")

    async def list_kbs(
        self, db: AsyncSession, tenant_id: int, project_id: int, skip: int = 0, limit: int = 100
    ) -> List[KnowledgeBase]:
        """List KBs for a project."""
        raise NotImplementedError("TODO")

    async def create_kb(self, db: AsyncSession, payload: KBCreate) -> KnowledgeBase:
        """Create a new knowledge base."""
        raise NotImplementedError("TODO")

    async def update_kb(
        self, db: AsyncSession, kb_id: int, payload: KBUpdate
    ) -> KnowledgeBase:
        """Update a knowledge base."""
        raise NotImplementedError("TODO")

    async def approve_kb(
        self, db: AsyncSession, kb_id: int, payload: KBApprove
    ) -> KnowledgeBase:
        """Approve or reject a knowledge base."""
        raise NotImplementedError("TODO")

    async def delete_kb(self, db: AsyncSession, kb_id: int) -> None:
        """Soft-delete a knowledge base."""
        raise NotImplementedError("TODO")


kb_service = KBService()
