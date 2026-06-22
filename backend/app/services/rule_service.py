"""
VIBE-CODING PROMPT — Replace all stub code below with full working implementation.

FILE: backend/app/services/rule_service.py
PURPOSE: Business Rule business logic service for CRUD and execution engine.
PRD SECTIONS: 5.1 (Tenant Isolation), 5.2 (RBAC), 7.2 (rules table), 9.2 (Rule Execution Agent)

WHAT TO BUILD:
  - get_rule(db, rule_id) → Retrieve rule by ID.
  - list_rules(db, tenant_id, project_id, skip, limit) → List rules for a project/schema.
  - create_rule(db, payload) → Create a new rule.
  - update_rule(db, rule_id, payload) → Update rule.
  - delete_rule(db, rule_id) → Soft-delete a rule.
  - execute_rules(db, data, project_id) → Load active rules, evaluate conditions, apply actions.

KEY REQUIREMENTS:
  - tenant_id must be present in all queries.
  - Rule engine supports IF/THEN/ELSE with AND/OR conditions.
  - condition JSON: operator (AND/OR), conditions array of {field, operator, value}.
  - actions JSON: array of {action, field, value} where action is set/derive/etc.
  - Priority field controls execution order (lower number = higher priority).
  - execute_rules loads only is_active=true rules, sorts by priority, evaluates sequentially.
  - Supported operators: ==, !=, <, <=, >, >=, contains, in.
  - Derive action supports simple math expressions (e.g., core * weight_per_core).
  - Soft-delete only.
  - Audit log all mutations and rule executions.

DATA MODELS / SCHEMAS:
  - DB Model: Rule (id, tenant_id, schema_id, name, description, version, condition, actions, priority, is_active).
  - Pydantic: RuleCreate, RuleUpdate.

DEPENDENCIES ALREADY IN FILE:
  - typing.List, typing.Optional
  - sqlalchemy.ext.asyncio.AsyncSession
  - app.db.models.Rule
  - app.schemas.rule

ACCEPTANCE CRITERIA:
  [ ] create_rule validates condition and actions JSON.
  [ ] execute_rules evaluates AND/OR trees correctly.
  [ ] execute_rules applies actions in priority order.
  [ ] list_rules filters by tenant_id + is_active.
  [ ] delete_rule is soft delete only.
  [ ] All methods use async SQLAlchemy queries.

TODO: Replace all stub code below with full working implementation.
"""

from typing import List, Optional

from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models import Rule
from app.schemas.rule import RuleCreate, RuleUpdate


class RuleService:
    """Service for rule CRUD and execution."""

    async def get_rule(self, db: AsyncSession, rule_id: int) -> Optional[Rule]:
        """Retrieve rule by ID."""
        raise NotImplementedError("TODO")

    async def list_rules(
        self, db: AsyncSession, tenant_id: int, project_id: int, skip: int = 0, limit: int = 100
    ) -> List[Rule]:
        """List rules for a project."""
        raise NotImplementedError("TODO")

    async def create_rule(self, db: AsyncSession, payload: RuleCreate) -> Rule:
        """Create a new rule."""
        raise NotImplementedError("TODO")

    async def update_rule(
        self, db: AsyncSession, rule_id: int, payload: RuleUpdate
    ) -> Rule:
        """Update a rule."""
        raise NotImplementedError("TODO")

    async def delete_rule(self, db: AsyncSession, rule_id: int) -> None:
        """Soft-delete a rule."""
        raise NotImplementedError("TODO")

    async def execute_rules(self, db: AsyncSession, data: dict, project_id: int) -> dict:
        """Execute active rules against extracted data.

        TODO: Load rules, evaluate conditions, apply actions.
        """
        raise NotImplementedError("TODO")


rule_service = RuleService()
