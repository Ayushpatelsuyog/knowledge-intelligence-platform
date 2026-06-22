"""
VIBE-CODING PROMPT — Replace all stub code below with full working implementation.

FILE: backend/app/services/audit_service.py
PURPOSE: Audit log business logic service for persistence and querying.
PRD SECTIONS: 5.1 (Tenant Isolation), 5.2 (RBAC), 7.2 (audit_logs table), 8.2 (Audit Logs)

WHAT TO BUILD:
  - create_audit_log(db, tenant_id, user_id, action, resource_type, resource_id, details, ip_address, user_agent) → Persist an audit log entry.
  - list_audit_logs(db, tenant_id, action, resource_type, skip, limit) → List audit logs for a tenant with optional filters.

KEY REQUIREMENTS:
  - tenant_id must be present in all queries.
  - action enum: create, update, delete, approve, reject, login, export, etc.
  - resource_type enum: tenant, user, project, kb, document, schema, rule, job, extraction, output.
  - old_values and new_values stored as JSON for traceability.
  - Audit logs are immutable; service only creates and lists, never updates or deletes.
  - Capture IP address and user_agent from request context.
  - created_at auto-set to current datetime.
  - Super Admin can query across tenants; others restricted to own tenant.

DATA MODELS / SCHEMAS:
  - DB Model: AuditLog (id, tenant_id, user_id, action, resource_type, resource_id, old_values, new_values, ip_address, user_agent, created_at).

DEPENDENCIES ALREADY IN FILE:
  - typing.List, typing.Optional
  - sqlalchemy.ext.asyncio.AsyncSession
  - app.db.models.AuditLog

ACCEPTANCE CRITERIA:
  [ ] create_audit_log inserts record with all fields populated.
  [ ] list_audit_logs filters by tenant_id and optional action/resource_type.
  [ ] list_audit_logs supports skip/limit pagination.
  [ ] Results ordered by created_at DESC (newest first).
  [ ] No update or delete methods exposed.
  [ ] All methods use async SQLAlchemy queries.

TODO: Replace all stub code below with full working implementation.
"""

from typing import List, Optional

from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models import AuditLog


class AuditService:
    """Service for audit log persistence and querying."""

    async def create_audit_log(
        self,
        db: AsyncSession,
        tenant_id: int,
        user_id: Optional[int],
        action: str,
        resource_type: str,
        resource_id: Optional[str],
        details: Optional[dict],
        ip_address: Optional[str],
        user_agent: Optional[str],
    ) -> AuditLog:
        """Persist an audit log entry.

        TODO: Insert record into DB.
        """
        raise NotImplementedError("TODO")

    async def list_audit_logs(
        self,
        db: AsyncSession,
        tenant_id: int,
        action: Optional[str] = None,
        resource_type: Optional[str] = None,
        skip: int = 0,
        limit: int = 100,
    ) -> List[AuditLog]:
        """List audit logs for a tenant with optional filters.

        TODO: Implement filtered query.
        """
        raise NotImplementedError("TODO")


audit_service = AuditService()
