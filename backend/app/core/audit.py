"""
FILE: backend/app/core/audit.py
PURPOSE: Audit logging decorator and async/sync write utilities for AKIP.
PRD SECTION: Section 13.4 (Audit Logging)

WHAT TO BUILD:
- `@audit_log(action, resource_type, get_resource_id=None)`: decorator that writes an audit log entry after the wrapped function succeeds.
  - Must support both async and sync functions (use `inspect.iscoroutinefunction`).
  - Extract resource_id via `get_resource_id` callable if provided, else fall back to `result.id` heuristic, else None.
  - Extract `user_id` from `Request.state.user_id` by scanning args/kwargs for a `fastapi.Request` instance.
- `_write_audit(...)`: async function that persists an audit log row to the DB (audit_logs table).
- `_write_audit_sync(...)`: sync counterpart for sync code paths.

KEY REQUIREMENTS:
- Mandatory audit events per PRD: login/logout, tenant/user CRUD, KB/doc approve/reject, schema/rule/mapping/template changes, job create/export, extraction approve/reject, output downloads.
- Audit log row must include: tenant_id, user_id, action, resource_type, resource_id, old_values, new_values, ip_address, user_agent, created_at.
- Audit logging MUST NOT raise exceptions that break the wrapped business logic; failures should be silently logged to stderr or a fallback logger.
- `_extract_resource_id` and `_extract_user` are private helpers.

DATA MODELS / SCHEMAS:
- AuditLog (ORM model in app/db/models.py)

DEPENDENCIES:
- functools, inspect, typing
- fastapi.Request
- app.db.models.AuditLog (for actual persistence)

ACCEPTANCE CRITERIA:
- [ ] Decorator works on async functions without breaking their return value.
- [ ] Decorator works on sync functions without breaking their return value.
- [ ] `_extract_resource_id` uses `get_resource_id` when provided, falls back to `result.id`.
- [ ] `_extract_user` finds `Request` in args/kwargs and reads `state.user_id`.
- [ ] `_write_audit` inserts a row into `audit_logs` table with all required fields.
- [ ] Audit write failures do not propagate exceptions to the caller.
- [ ] Old values and new values are captured when available (e.g., on update/delete).

TODO: Replace all stub code below with full working implementation.
"""

"""Audit log decorator and utilities."""

import functools
import inspect
from typing import Any, Callable, Optional

from fastapi import Request


def audit_log(
    action: str,
    resource_type: str,
    get_resource_id: Optional[Callable[..., Any]] = None,
) -> Callable:
    """Decorator to log an audit entry after a function call.

    Args:
        action: Human-readable action name (e.g., 'create_user').
        resource_type: Type of resource being modified.
        get_resource_id: Optional callable to extract resource ID from args.

    Returns:
        Decorated function.
    """

    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        async def async_wrapper(*args: Any, **kwargs: Any) -> Any:
            result = await func(*args, **kwargs)
            await _write_audit(
                action=action,
                resource_type=resource_type,
                resource_id=_extract_resource_id(get_resource_id, args, kwargs, result),
                user=_extract_user(args, kwargs),
                details={"args": str(args), "kwargs": str(kwargs)},
            )
            return result

        @functools.wraps(func)
        def sync_wrapper(*args: Any, **kwargs: Any) -> Any:
            result = func(*args, **kwargs)
            _write_audit_sync(
                action=action,
                resource_type=resource_type,
                resource_id=_extract_resource_id(get_resource_id, args, kwargs, result),
                user=_extract_user(args, kwargs),
                details={"args": str(args), "kwargs": str(kwargs)},
            )
            return result

        if inspect.iscoroutinefunction(func):
            return async_wrapper
        return sync_wrapper

    return decorator


def _extract_resource_id(
    getter: Optional[Callable[..., Any]],
    args: tuple,
    kwargs: dict,
    result: Any,
) -> Optional[str]:
    """Extract resource ID using getter or heuristics."""
    if getter is not None:
        try:
            return str(getter(*args, **kwargs, result=result))
        except Exception:
            pass
    if result is not None and hasattr(result, "id"):
        return str(result.id)
    return None


def _extract_user(args: tuple, kwargs: dict) -> Optional[str]:
    """Extract user identifier from function arguments."""
    for arg in list(args) + list(kwargs.values()):
        if isinstance(arg, Request):
            return str(getattr(arg.state, "user_id", None))
    return None


async def _write_audit(
    action: str,
    resource_type: str,
    resource_id: Optional[str],
    user: Optional[str],
    details: dict,
) -> None:
    """Asynchronously write an audit log entry.

    TODO: Implement actual async audit log persistence.
    """
    pass


def _write_audit_sync(
    action: str,
    resource_type: str,
    resource_id: Optional[str],
    user: Optional[str],
    details: dict,
) -> None:
    """Synchronously write an audit log entry.

    TODO: Implement actual sync audit log persistence.
    """
    pass
