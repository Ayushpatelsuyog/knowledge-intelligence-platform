"""
FILE: backend/app/db/base.py
PURPOSE: SQLAlchemy declarative base and tenant-aware mixin for AKIP ORM models.
PRD SECTION: Section 7.1 (ORM Base & Mixins)

WHAT TO BUILD:
- `Base`: SQLAlchemy `declarative_base()` instance used by all ORM models.
- `TenantMixin`: mixin class providing common audit/tenant fields for every table:
  - `id`: primary key (auto-increment Integer or UUID; stub uses Integer).
  - `tenant_id`: foreign key to tenant, NOT NULL, indexed.
  - `created_at`: datetime, default now, NOT NULL.
  - `updated_at`: datetime, auto-update, NOT NULL.
  - `created_by`: nullable FK to user.
  - `updated_by`: nullable FK to user.
  - `is_deleted`: boolean default False, indexed (soft delete).
  - `__tablename__`: auto-generated from lowercase class name via `@declared_attr.directive`.

KEY REQUIREMENTS:
- Every table MUST include `tenant_id` + `is_deleted` filtering in all queries.
- PRD specifies UUID PKs, but current stub may use Integer PKs for local dev; align with PRD where possible.
- Use `DateTime(timezone=True)` with UTC defaults.

DATA MODELS / SCHEMAS:
- Base, TenantMixin (no tables defined here, but used by all models)

DEPENDENCIES:
- datetime, typing
- sqlalchemy (Column, DateTime, ForeignKey, Integer, Boolean, String)
- sqlalchemy.orm (declarative_base, declared_attr)

ACCEPTANCE CRITERIA:
- [ ] `Base` is a valid SQLAlchemy declarative base.
- [ ] `TenantMixin` provides all required columns: id, tenant_id, created_at, updated_at, created_by, updated_by, is_deleted.
- [ ] `TenantMixin.__tablename__` auto-generates from class name lowercase.
- [ ] All models in app/db/models.py inherit from Base and optionally TenantMixin.
- [ ] Soft-delete flag `is_deleted` exists and is indexed.

TODO: Replace all stub code below with full working implementation.
"""

"""SQLAlchemy base class and tenant mixin."""

from datetime import datetime, timezone
from typing import Any

from sqlalchemy import Column, DateTime, ForeignKey, Integer, Boolean, String
from sqlalchemy.orm import declarative_base, declared_attr

Base: Any = declarative_base()


class TenantMixin:
    """Mixin providing common tenant-scoped audit fields.

    Attributes:
        id: Primary key.
        tenant_id: Foreign key to the tenant.
        created_at: Timestamp when record was created.
        updated_at: Timestamp when record was last updated.
        created_by: User ID who created the record.
        updated_by: User ID who last updated the record.
        is_deleted: Soft-delete flag.
    """

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    tenant_id = Column(Integer, ForeignKey("tenant.id"), nullable=False, index=True)
    created_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False,
    )
    updated_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
        nullable=False,
    )
    created_by = Column(Integer, ForeignKey("user.id"), nullable=True)
    updated_by = Column(Integer, ForeignKey("user.id"), nullable=True)
    is_deleted = Column(Boolean, default=False, nullable=False, index=True)

    @declared_attr.directive
    def __tablename__(cls) -> str:
        """Auto-generate table name from class name."""
        return cls.__name__.lower()
