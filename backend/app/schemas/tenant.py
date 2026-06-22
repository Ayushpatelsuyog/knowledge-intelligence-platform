"""
FILE: backend/app/schemas/tenant.py
PURPOSE: Tenant request/response Pydantic schemas for AKIP multi-tenant SaaS.
PRD SECTION: Section 7.2 (Core Tables - tenants), Section 5.1 (Tenant Isolation Model)

WHAT TO BUILD:
- `TenantBase`: name, slug, description, is_active.
- `TenantCreate`: inherits TenantBase; used by Super Admin to create tenants.
- `TenantUpdate`: optional name, description, is_active, plan, status, max_users, max_projects, max_storage_gb, settings.
- `TenantOut`: id, created_at, updated_at plus TenantBase fields.
- `TenantPlan` enum: free, starter, professional, enterprise.
- `TenantStatus` enum: active, suspended, pending.

KEY REQUIREMENTS:
- Slug must be unique subdomain identifier.
- Plan and status enums must match PRD exactly.
- Super Admin manages tenants; Tenant Admin manages own tenant.
- `model_config = {"from_attributes": True}` on output schema.

DATA MODELS / SCHEMAS:
- TenantBase, TenantCreate, TenantUpdate, TenantOut

DEPENDENCIES: datetime, typing, pydantic (BaseModel, Field)

ACCEPTANCE CRITERIA:
- [ ] TenantBase validates name and slug presence.
- [ ] TenantUpdate allows partial updates.
- [ ] TenantOut includes id, created_at, updated_at.
- [ ] Enums match PRD (plan: free/starter/professional/enterprise; status: active/suspended/pending).
- [ ] Output schema supports ORM serialization.

TODO: Replace all stub code below with full working implementation.
"""

"""Tenant-related Pydantic schemas."""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


class TenantBase(BaseModel):
    """Base tenant schema."""

    name: str = Field(..., max_length=255, description="Tenant display name")
    slug: str = Field(..., max_length=255, description="Tenant unique slug")
    description: Optional[str] = Field(None, description="Tenant description")
    is_active: bool = Field(default=True, description="Whether tenant is active")


class TenantCreate(TenantBase):
    """Schema for creating a new tenant."""

    pass


class TenantUpdate(BaseModel):
    """Schema for updating an existing tenant."""

    name: Optional[str] = Field(None, max_length=255)
    description: Optional[str] = None
    is_active: Optional[bool] = None


class TenantOut(TenantBase):
    """Tenant output schema."""

    id: int = Field(..., description="Tenant ID")
    created_at: datetime = Field(..., description="Creation timestamp")
    updated_at: datetime = Field(..., description="Last update timestamp")

    model_config = {"from_attributes": True}
