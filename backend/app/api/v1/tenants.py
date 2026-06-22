"""
VIBE-CODING PROMPT — Replace all stub code below with full working implementation.

FILE: backend/app/api/v1/tenants.py
PURPOSE: Tenant management API routes (Super Admin only).
PRD SECTIONS: 5.1 (Tenant Isolation), 5.2 (RBAC), 6.1 (Project Structure), 8.2 (Core CRUD)

WHAT TO BUILD:
  - GET  /api/v1/tenants        → List all tenants (paginated, Super Admin only).
  - POST /api/v1/tenants        → Create a new tenant.
  - GET  /api/v1/tenants/{id}   → Retrieve tenant by ID.
  - PUT  /api/v1/tenants/{id}   → Update tenant (name, slug, plan, status, limits, settings).
  - DELETE /api/v1/tenants/{id} → Soft-delete a tenant (set is_deleted=true).

KEY REQUIREMENTS:
  - ALL endpoints require Super Admin role. Return 403 otherwise.
  - tenant slug must be globally unique.
  - Enforce plan limits: max_users, max_projects, max_storage_gb.
  - Row-level tenant isolation: all downstream queries must include tenant_id.
  - Soft deletes only (is_deleted flag). Never hard-delete.
  - Audit log every create/update/delete action.

DATA MODELS / SCHEMAS:
  - DB Model: Tenant (id, name, slug, plan, status, max_users, max_projects, max_storage_gb, settings).
  - Pydantic: TenantCreate, TenantOut, TenantUpdate.

DEPENDENCIES ALREADY IN FILE:
  - fastapi (APIRouter, Depends, HTTPException, status)
  - typing.List
  - sqlalchemy.ext.asyncio.AsyncSession
  - app.db.session.get_db
  - app.schemas.tenant

ACCEPTANCE CRITERIA:
  [ ] Only super_admin can access these endpoints.
  [ ] Create tenant validates slug uniqueness.
  [ ] List supports skip/limit pagination.
  [ ] Update preserves created_at and updates updated_at.
  [ ] Delete is a soft delete (is_deleted=true).
  [ ] All responses use TenantOut schema consistently.

TODO: Replace all stub code below with full working implementation.
"""

from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.schemas.tenant import TenantCreate, TenantOut, TenantUpdate

router = APIRouter()


@router.get("/", response_model=List[TenantOut])
async def list_tenants(
    skip: int = 0,
    limit: int = 100,
    db: AsyncSession = Depends(get_db),
) -> List[TenantOut]:
    """List all tenants.

    TODO: Add super admin role check.
    """
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="TODO: implement tenant list",
    )


@router.post("/", response_model=TenantOut, status_code=status.HTTP_201_CREATED)
async def create_tenant(
    payload: TenantCreate,
    db: AsyncSession = Depends(get_db),
) -> TenantOut:
    """Create a new tenant.

    TODO: Add super admin role check.
    """
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="TODO: implement tenant creation",
    )


@router.get("/{tenant_id}", response_model=TenantOut)
async def get_tenant(
    tenant_id: int,
    db: AsyncSession = Depends(get_db),
) -> TenantOut:
    """Retrieve a tenant by ID."""
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="TODO: implement tenant retrieval",
    )


@router.put("/{tenant_id}", response_model=TenantOut)
async def update_tenant(
    tenant_id: int,
    payload: TenantUpdate,
    db: AsyncSession = Depends(get_db),
) -> TenantOut:
    """Update a tenant."""
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="TODO: implement tenant update",
    )


@router.delete("/{tenant_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_tenant(
    tenant_id: int,
    db: AsyncSession = Depends(get_db),
) -> None:
    """Soft-delete a tenant."""
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="TODO: implement tenant deletion",
    )
