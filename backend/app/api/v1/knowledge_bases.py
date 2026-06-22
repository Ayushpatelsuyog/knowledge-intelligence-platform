"""
VIBE-CODING PROMPT — Replace all stub code below with full working implementation.

FILE: backend/app/api/v1/knowledge_bases.py
PURPOSE: Knowledge Base API routes with admin approval workflow.
PRD SECTIONS: 5.1 (Tenant Isolation), 5.2 (RBAC), 5.3 (Permission Matrix), 6.1, 8.2

WHAT TO BUILD:
  - GET  /api/v1/knowledge-bases          → List KBs for tenant/project.
  - POST /api/v1/knowledge-bases          → Create a new KB (Tenant Admin).
  - GET  /api/v1/knowledge-bases/{id}    → Retrieve KB by ID.
  - PUT  /api/v1/knowledge-bases/{id}    → Update KB details.
  - POST /api/v1/knowledge-bases/{id}/approve → Approve or reject KB (Tenant Admin).
  - DELETE /api/v1/knowledge-bases/{id} → Soft-delete a KB.

KEY REQUIREMENTS:
  - tenant_id from auth context; enforce isolation.
  - KB status lifecycle: draft → pending_approval → approved → archived.
  - Only Tenant Admin can approve/reject KBs.
  - On approval, trigger indexing pipeline (Qdrant + Neo4j graph build).
  - Track approved_by, approved_at.
  - Soft-delete only.

DATA MODELS / SCHEMAS:
  - DB Model: KnowledgeBase (id, tenant_id, project_id, name, description, status, embedding_model, graph_status, settings, approved_by, approved_at).
  - Pydantic: KBCreate, KBOut, KBUpdate, KBApprove.

DEPENDENCIES ALREADY IN FILE:
  - fastapi (APIRouter, Depends, HTTPException, status)
  - typing.List
  - sqlalchemy.ext.asyncio.AsyncSession
  - app.db.session.get_db
  - app.schemas.knowledge_base

ACCEPTANCE CRITERIA:
  [ ] List returns only KBs for caller's tenant.
  [ ] Create sets status=draft and tracks created_by.
  [ ] Approve transitions status to approved and sets approved_by/at.
  [ ] Reject keeps status as pending_approval or returns to draft.
  [ ] On approval, queue background indexing job (RabbitMQ).
  [ ] Unauthorized approval attempts return 403.

TODO: Replace all stub code below with full working implementation.
"""

from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.schemas.knowledge_base import KBApprove, KBCreate, KBOut, KBUpdate

router = APIRouter()


@router.get("/", response_model=List[KBOut])
async def list_knowledge_bases(
    skip: int = 0,
    limit: int = 100,
    db: AsyncSession = Depends(get_db),
) -> List[KBOut]:
    """List knowledge bases for the current tenant/project."""
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="TODO: implement KB list",
    )


@router.post("/", response_model=KBOut, status_code=status.HTTP_201_CREATED)
async def create_knowledge_base(
    payload: KBCreate,
    db: AsyncSession = Depends(get_db),
) -> KBOut:
    """Create a new knowledge base."""
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="TODO: implement KB creation",
    )


@router.get("/{kb_id}", response_model=KBOut)
async def get_knowledge_base(
    kb_id: int,
    db: AsyncSession = Depends(get_db),
) -> KBOut:
    """Retrieve a knowledge base by ID."""
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="TODO: implement KB retrieval",
    )


@router.put("/{kb_id}", response_model=KBOut)
async def update_knowledge_base(
    kb_id: int,
    payload: KBUpdate,
    db: AsyncSession = Depends(get_db),
) -> KBOut:
    """Update a knowledge base."""
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="TODO: implement KB update",
    )


@router.post("/{kb_id}/approve", response_model=KBOut)
async def approve_knowledge_base(
    kb_id: int,
    payload: KBApprove,
    db: AsyncSession = Depends(get_db),
) -> KBOut:
    """Approve or reject a knowledge base."""
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="TODO: implement KB approval",
    )


@router.delete("/{kb_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_knowledge_base(
    kb_id: int,
    db: AsyncSession = Depends(get_db),
) -> None:
    """Soft-delete a knowledge base."""
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="TODO: implement KB deletion",
    )
