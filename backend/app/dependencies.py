"""
FILE: backend/app/dependencies.py
PURPOSE: FastAPI dependency providers for database sessions, JWT authentication, RBAC, and tenant context.
PRD SECTION: Section 6.1 (Project Structure), Section 8.1 (Authentication), Section 13.2 (Authorization)

WHAT TO BUILD:
- `get_db()`: async generator yielding an AsyncSession from AsyncSessionLocal, closing gracefully.
- `get_current_user(token, db) -> UserOut`: decode JWT access token, query DB for user by payload["sub"], verify user is active, return UserOut.
- `require_role(required_role)`: dependency factory returning a role-checker dependency. It must compare `current_user.role` (or roles list) against `required_role`, raising HTTPException 403 on mismatch.
- `get_tenant_context(current_user) -> dict`: return dict with `tenant_id` and `user_id` from the authenticated user.

KEY REQUIREMENTS:
- OAuth2PasswordBearer token URL must be `/api/v1/auth/login`.
- Invalid or expired tokens raise 401 with `WWW-Authenticate: Bearer` header.
- Inactive users raise 401.
- Role enforcement raises 403.
- Tenant context is derived from the authenticated user, never from request body.

DATA MODELS / SCHEMAS:
- UserOut (from app.schemas.user)

DEPENDENCIES:
- fastapi (Depends, HTTPException, status, OAuth2PasswordBearer)
- sqlalchemy.ext.asyncio (AsyncSession)
- app.core.security.decode_access_token
- app.db.session.AsyncSessionLocal
- app.schemas.user.UserOut

ACCEPTANCE CRITERIA:
- [ ] `get_db` yields AsyncSession and always closes in finally.
- [ ] `get_current_user` decodes token, fetches user from DB, checks `is_active`.
- [ ] `get_current_user` raises 401 for invalid, expired, or missing token.
- [ ] `get_current_user` raises 401 if user not found or inactive.
- [ ] `require_role("tenant_admin")` returns a dependency that raises 403 for non-matching roles.
- [ ] `get_tenant_context` returns `{"tenant_id": ..., "user_id": ...}`.

TODO: Replace all stub code below with full working implementation.
"""

"""FastAPI dependency providers."""

from typing import AsyncGenerator, Optional

from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.security import decode_access_token
from app.db.session import AsyncSessionLocal
from app.schemas.user import UserOut

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/login")


async def get_db() -> AsyncGenerator[AsyncSession, None]:
    """Yield an async database session.

    Yields:
        AsyncSession: SQLAlchemy async session.
    """
    async with AsyncSessionLocal() as session:
        try:
            yield session
        finally:
            await session.close()


async def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: AsyncSession = Depends(get_db),
) -> UserOut:
    """Resolve the current authenticated user from JWT token.

    Args:
        token: JWT access token.
        db: Database session.

    Returns:
        UserOut: Current user representation.

    Raises:
        HTTPException: If token is invalid or user not found.
    """
    payload = decode_access_token(token)
    if payload is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )
    # TODO: Fetch user from database using payload["sub"] (user_id)
    # user = await user_service.get_user_by_id(db, payload["sub"])
    # if user is None or not user.is_active:
    #     raise HTTPException(status_code=401, detail="User not found or inactive")
    raise NotImplementedError("TODO: implement user retrieval from DB")


async def require_role(required_role: str):
    """Dependency factory to enforce role-based access.

    Args:
        required_role: Required role name.

    Returns:
        Dependency callable that validates user role.
    """

    async def role_checker(
        current_user: UserOut = Depends(get_current_user),
    ) -> UserOut:
        """Check if current user has required role."""
        # TODO: Implement role validation logic
        # if required_role not in current_user.roles:
        #     raise HTTPException(
        #         status_code=status.HTTP_403_FORBIDDEN,
        #         detail=f"Role '{required_role}' required",
        #     )
        return current_user

    return role_checker


async def get_tenant_context(
    current_user: UserOut = Depends(get_current_user),
) -> dict:
    """Extract tenant context from the current user.

    Args:
        current_user: Current authenticated user.

    Returns:
        dict containing tenant_id and related context.
    """
    # TODO: Build tenant context from user data
    return {
        "tenant_id": getattr(current_user, "tenant_id", None),
        "user_id": getattr(current_user, "id", None),
    }
