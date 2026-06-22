"""
FILE: backend/app/schemas/project.py
PURPOSE: Project request/response Pydantic schemas for AKIP workspaces.
PRD SECTION: Section 7.2 (Core Tables - projects), Section 5.3 (Permission Matrix)

WHAT TO BUILD:
- `ProjectBase`: name, description, is_active, settings (optional dict).
- `ProjectCreate`: inherits ProjectBase + tenant_id.
- `ProjectUpdate`: optional name, description, is_active, settings.
- `ProjectOut`: id, tenant_id, created_at, updated_at + ProjectBase fields.
- `ProjectUserAssign`: user_id + role_in_project for many-to-many assignment.

KEY REQUIREMENTS:
- Projects belong to a tenant and can have many users via ProjectUser association.
- Tenant Admin can CRUD own projects; Reviewer/User can read.
- `model_config = {"from_attributes": True}` on output schema.

DATA MODELS / SCHEMAS:
- ProjectBase, ProjectCreate, ProjectUpdate, ProjectOut, ProjectUserAssign

DEPENDENCIES: datetime, typing, pydantic (BaseModel, Field)

ACCEPTANCE CRITERIA:
- [ ] ProjectBase validates name presence.
- [ ] ProjectUpdate allows partial updates.
- [ ] ProjectOut includes id, tenant_id, created_at, updated_at.
- [ ] Settings field accepts arbitrary JSON dict.
- [ ] Output schema supports ORM serialization.

TODO: Replace all stub code below with full working implementation.
"""

"""Project-related Pydantic schemas."""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


class ProjectBase(BaseModel):
    """Base project schema."""

    name: str = Field(..., max_length=255, description="Project name")
    description: Optional[str] = Field(None, description="Project description")
    is_active: bool = Field(default=True, description="Project active status")


class ProjectCreate(ProjectBase):
    """Schema for creating a new project."""

    tenant_id: int = Field(..., description="Tenant ID")


class ProjectOut(ProjectBase):
    """Project output schema."""

    id: int = Field(..., description="Project ID")
    tenant_id: int = Field(..., description="Tenant ID")
    created_at: datetime = Field(..., description="Creation timestamp")
    updated_at: datetime = Field(..., description="Last update timestamp")

    model_config = {"from_attributes": True}
