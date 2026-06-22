"""
VIBE-CODING PROMPT — Replace all stub code below with full working implementation.

FILE: backend/app/services/tenant_service.py
PURPOSE: Tenant business logic service for CRUD and management.
PRD SECTIONS: 5.1 (Tenant Isolation), 5.2 (RBAC), 7.2 (tenants table)

WHAT TO BUILD:
  - get_tenant(db, tenant_id) → Retrieve tenant by ID.
  - list_tenants(db, skip, limit) → List all tenants with pagination.
  - create_tenant(db, payload) → Create a new tenant with unique slug.
  - update_tenant(db, tenant_id, payload) → Update tenant details.
  - delete_tenant(db, tenant_id) → Soft-delete a tenant.

KEY REQUIREMENTS:
  - Slug must be globally unique (case-insensitive).
  - Enforce plan limits on creation: max_users, max_projects, max_storage_gb.
  - Soft-delete only (set is_deleted=true or status=suspended).
  - Validate plan enum: free, starter, professional, enterprise.
  - Settings JSON is tenant-specific config; merge on update rather than overwrite.
  - Audit log all create/update/delete actions.

DATA MODELS / SCHEMAS:
  - DB Model: Tenant (id, name, slug, plan, status, max_users, max_projects, max_storage_gb, settings).
  - Pydantic: TenantCreate, TenantUpdate.

DEPENDENCIES ALREADY IN FILE:
  - typing.List, typing.Optional
  - sqlalchemy.ext.asyncio.AsyncSession
  - app.db.models.Tenant
  - app.schemas.tenant

ACCEPTANCE CRITERIA:
  [ ] get_tenant returns tenant or None if not found / deleted.
  [ ] create_tenant validates slug uniqueness.
  [ ] update_tenant preserves created_at, updates updated_at.
  [ ] delete_tenant is soft delete only.
  [ ] list_tenants respects skip/limit and excludes deleted tenants.

TODO: Replace all stub code below with full working implementation.
"""

from typing import List, Optional

from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models import Tenant
from app.schemas.tenant import TenantCreate, TenantUpdate


class TenantService:
    """Service for tenant CRUD and management."""

    async def get_tenant(self, db: AsyncSession, tenant_id: int) -> Optional[Tenant]:
        """Retrieve tenant by ID.

        TODO: Implement async DB query.
        """
        raise NotImplementedError("TODO")

    async def list_tenants(
        self, db: AsyncSession, skip: int = 0, limit: int = 100
    ) -> List[Tenant]:
        """List tenants with pagination.

        TODO: Implement async DB query.
        """
        raise NotImplementedError("TODO")

    async def create_tenant(self, db: AsyncSession, payload: TenantCreate) -> Tenant:
        """Create a new tenant.

        TODO: Validate slug uniqueness, insert record.
        """
        raise NotImplementedError("TODO")

    async def update_tenant(
        self, db: AsyncSession, tenant_id: int, payload: TenantUpdate
    ) -> Tenant:
        """Update tenant details.

        TODO: Fetch, apply changes, commit.
        """
        raise NotImplementedError("TODO")

    async def delete_tenant(self, db: AsyncSession, tenant_id: int) -> None:
        """Soft-delete a tenant.

        TODO: Set is_active=False or is_deleted=True.
        """
        raise NotImplementedError("TODO")


tenant_service = TenantService()
