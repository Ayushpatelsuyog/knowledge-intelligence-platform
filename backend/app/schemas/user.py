"""
FILE: backend/app/schemas/user.py
PURPOSE: User request/response Pydantic schemas for AKIP multi-tenant RBAC.
PRD SECTION: Section 7.2 (Core Tables - users), Section 5.2 (User Roles & Permissions)

WHAT TO BUILD:
- `UserBase`: email (EmailStr), full_name, role, is_active.
- `UserCreate`: inherits UserBase + password (min 12 chars per PRD 13.1) + tenant_id.
- `UserUpdate`: optional email, full_name, role, is_active, password.
- `UserOut`: id, tenant_id, created_at, updated_at, last_login_at + UserBase fields.
- `UserRole` enum: super_admin, tenant_admin, reviewer, user, api_service.
- `UserStatus` enum: active, inactive, pending.

KEY REQUIREMENTS:
- Email must be unique per tenant (not globally unique).
- Role must match RBAC matrix from PRD Section 5.3.
- Password policy: min 12 chars, mixed case, number, symbol (Phase 1 may use min 8 in stub; align with PRD).
- `model_config = {"from_attributes": True}` on output schema.

DATA MODELS / SCHEMAS:
- UserBase, UserCreate, UserUpdate, UserOut

DEPENDENCIES: datetime, typing, pydantic (BaseModel, EmailStr, Field)

ACCEPTANCE CRITERIA:
- [ ] UserBase validates email format.
- [ ] UserCreate requires password meeting complexity.
- [ ] UserOut includes id, tenant_id, created_at, updated_at, last_login_at.
- [ ] Role enum matches PRD exactly.
- [ ] Output schema supports ORM serialization.

TODO: Replace all stub code below with full working implementation.
"""

"""User-related Pydantic schemas."""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, EmailStr, Field


class UserBase(BaseModel):
    """Base user schema."""

    email: EmailStr = Field(..., description="User email address")
    full_name: Optional[str] = Field(None, max_length=255, description="Full name")
    role: str = Field(default="user", description="User role")
    is_active: bool = Field(default=True, description="Account active status")


class UserCreate(UserBase):
    """Schema for creating a new user."""

    password: str = Field(..., min_length=8, description="User password")
    tenant_id: int = Field(..., description="Associated tenant ID")


class UserUpdate(BaseModel):
    """Schema for updating an existing user."""

    email: Optional[EmailStr] = None
    full_name: Optional[str] = Field(None, max_length=255)
    role: Optional[str] = None
    is_active: Optional[bool] = None
    password: Optional[str] = Field(None, min_length=8)


class UserOut(UserBase):
    """User output schema."""

    id: int = Field(..., description="User ID")
    tenant_id: int = Field(..., description="Tenant ID")
    created_at: datetime = Field(..., description="Creation timestamp")
    updated_at: datetime = Field(..., description="Last update timestamp")

    model_config = {"from_attributes": True}
