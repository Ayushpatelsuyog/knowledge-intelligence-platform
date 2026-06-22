"""
VIBE-CODING PROMPT — Replace all stub code below with full working implementation.

FILE: backend/app/services/user_service.py
PURPOSE: User business logic service for CRUD, authentication support, and password management.
PRD SECTIONS: 5.1 (Tenant Isolation), 5.2 (RBAC), 5.3 (Permission Matrix), 7.2 (users table)

WHAT TO BUILD:
  - get_user(db, user_id) → Retrieve user by ID.
  - get_user_by_email(db, email) → Retrieve user by email (for login).
  - list_users(db, tenant_id, skip, limit) → List users for a tenant.
  - create_user(db, payload) → Create user with Argon2id hashed password.
  - update_user(db, user_id, payload) → Update user details / role.
  - delete_user(db, user_id) → Soft-delete a user.
  - authenticate(db, email, password) → Verify credentials and return user.

KEY REQUIREMENTS:
  - Password hashing with Argon2id via app.core.security.hash_password / verify_password.
  - Email uniqueness enforced per tenant.
  - Role enum: super_admin, tenant_admin, reviewer, user, api_service.
  - Status enum: active, inactive, pending.
  - Prevent deletion of the last Tenant Admin in a tenant.
  - On successful authentication, update last_login_at.
  - Soft-delete only.
  - Audit log all create/update/delete/role-change events.

DATA MODELS / SCHEMAS:
  - DB Model: User (id, tenant_id, email, password_hash, full_name, role, status, last_login_at).
  - Pydantic: UserCreate, UserUpdate.

DEPENDENCIES ALREADY IN FILE:
  - typing.List, typing.Optional
  - sqlalchemy.ext.asyncio.AsyncSession
  - app.core.security (hash_password, verify_password)
  - app.db.models.User
  - app.schemas.user

ACCEPTANCE CRITERIA:
  [ ] create_user hashes password before storing.
  [ ] authenticate returns user only if password matches and status=active.
  [ ] list_users filters by tenant_id and excludes deleted users.
  [ ] update_user prevents email collisions within tenant.
  [ ] delete_user prevents removing the last tenant_admin.
  [ ] All methods use async SQLAlchemy queries.

TODO: Replace all stub code below with full working implementation.
"""

from typing import List, Optional

from sqlalchemy.ext.asyncio import AsyncSession

from app.core.security import hash_password, verify_password
from app.db.models import User
from app.schemas.user import UserCreate, UserUpdate


class UserService:
    """Service for user CRUD and authentication support."""

    async def get_user(self, db: AsyncSession, user_id: int) -> Optional[User]:
        """Retrieve user by ID.

        TODO: Implement async DB query.
        """
        raise NotImplementedError("TODO")

    async def get_user_by_email(self, db: AsyncSession, email: str) -> Optional[User]:
        """Retrieve user by email.

        TODO: Implement async DB query.
        """
        raise NotImplementedError("TODO")

    async def list_users(
        self, db: AsyncSession, tenant_id: int, skip: int = 0, limit: int = 100
    ) -> List[User]:
        """List users for a tenant.

        TODO: Implement async DB query.
        """
        raise NotImplementedError("TODO")

    async def create_user(self, db: AsyncSession, payload: UserCreate) -> User:
        """Create a new user with hashed password.

        TODO: Hash password, insert record.
        """
        raise NotImplementedError("TODO")

    async def update_user(
        self, db: AsyncSession, user_id: int, payload: UserUpdate
    ) -> User:
        """Update user details.

        TODO: Fetch, apply changes, commit.
        """
        raise NotImplementedError("TODO")

    async def delete_user(self, db: AsyncSession, user_id: int) -> None:
        """Soft-delete a user.

        TODO: Set is_active=False.
        """
        raise NotImplementedError("TODO")

    async def authenticate(
        self, db: AsyncSession, email: str, password: str
    ) -> Optional[User]:
        """Authenticate user by email and password.

        TODO: Fetch user, verify password.
        """
        raise NotImplementedError("TODO")


user_service = UserService()
