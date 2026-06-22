"""
FILE: backend/app/schemas/audit.py
PURPOSE: Audit log request/response Pydantic schemas for AKIP immutable audit trail.
PRD SECTION: Section 7.2 (Core Tables - audit_logs), Section 13.4 (Audit Logging)

WHAT TO BUILD:
- `AuditLogOut`: id, tenant_id, user_id, action (create/update/delete/approve/reject/login/export/etc.), resource_type (tenant/user/project/kb/document/schema/rule/job/extraction/output), resource_id, old_values (JSON), new_values (JSON), ip_address, user_agent, created_at.
- `AuditLogQuery`: filters for listing audit logs (action, resource_type, resource_id, date_from, date_to, user_id).

KEY REQUIREMENTS:
- Audit logs are immutable; no update or delete endpoints.
- Every significant action must be logged: login/logout, tenant/user CRUD, KB/doc approve/reject, schema/rule/mapping/template changes, job create/export, extraction approve/reject, output downloads.
- IP address and user agent captured from request headers.
- old_values and new_values store snapshot JSON for updates.
- Tenant isolation enforced in queries.

DATA MODELS / SCHEMAS:
- AuditLogOut, AuditLogQuery

DEPENDENCIES: datetime, typing, pydantic (BaseModel, Field)

ACCEPTANCE CRITERIA:
- [ ] AuditLogOut includes all required fields per PRD Section 7.2.
- [ ] Action and resource_type enums cover all mandatory events.
- [ ] AuditLogQuery supports filtering by action, resource_type, date range, user_id.
- [ ] No update/delete schemas provided (audit logs are append-only).
- [ ] Output schema supports ORM serialization.

TODO: Replace all stub code below with full working implementation.
"""

"""Audit log Pydantic schemas."""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


class AuditLogOut(BaseModel):
    """Audit log output schema."""

    id: int = Field(..., description="Audit log ID")
    tenant_id: int = Field(..., description="Tenant ID")
    user_id: Optional[int] = Field(None, description="User ID")
    action: str = Field(..., description="Action performed")
    resource_type: str = Field(..., description="Resource type")
    resource_id: Optional[str] = Field(None, description="Resource identifier")
    details: Optional[dict] = Field(None, description="Additional details JSON")
    ip_address: Optional[str] = Field(None, description="Client IP address")
    user_agent: Optional[str] = Field(None, description="Client user agent")
    created_at: datetime = Field(..., description="Timestamp")

    model_config = {"from_attributes": True}
