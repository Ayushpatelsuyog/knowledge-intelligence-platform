"""
FILE: backend/app/core/security.py
PURPOSE: JWT token creation/decoding and Argon2id password hashing for AKIP authentication.
PRD SECTION: Section 13.1 (Authentication)

WHAT TO BUILD:
- `verify_password(plain, hashed) -> bool`: verify raw password against Argon2id hash using passlib CryptContext.
- `hash_password(password) -> str`: hash password with Argon2id.
- `create_access_token(data, expires_delta) -> str`: create JWT with `type="access"`, default 30 minutes.
- `create_refresh_token(data, expires_delta) -> str`: create JWT with `type="refresh"`, default 7 days.
- `decode_access_token(token) -> Optional[dict]`: decode JWT, validate `type="access"`, return payload or None.
- `decode_refresh_token(token) -> Optional[dict]`: decode JWT, validate `type="refresh"`, return payload or None.

KEY REQUIREMENTS:
- Use HS256 algorithm with `settings.SECRET_KEY` and `settings.ALGORITHM`.
- Password hashing must use Argon2id (passlib `CryptContext(schemes=["argon2"], deprecated="auto")`).
- Tokens must include `exp` (expiration) and `type` claims.
- Decoding must return `None` on any JWTError or type mismatch (never raise).

DATA MODELS / SCHEMAS: None.

DEPENDENCIES:
- datetime, typing
- jose (JWTError, jwt)
- passlib.context (CryptContext)
- app.config.settings

ACCEPTANCE CRITERIA:
- [ ] `hash_password` returns a non-empty Argon2id hash string.
- [ ] `verify_password` returns True for matching plain/hash pair.
- [ ] `verify_password` returns False for non-matching pair.
- [ ] `create_access_token` includes `exp` and `type="access"`.
- [ ] `create_refresh_token` includes `exp` and `type="refresh"`.
- [ ] `decode_access_token` returns payload dict for valid access token; None for refresh token or invalid token.
- [ ] `decode_refresh_token` returns payload dict for valid refresh token; None for access token or invalid token.
- [ ] All functions are pure and do not rely on global mutable state beyond settings.

TODO: Replace all stub code below with full working implementation.
"""

"""Security utilities: JWT, password hashing with Argon2."""

from datetime import datetime, timedelta, timezone
from typing import Any, Optional

from jose import JWTError, jwt
from passlib.context import CryptContext

from app.config import settings

# Argon2 password hashing context
pwd_context = CryptContext(schemes=["argon2"], deprecated="auto")


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verify a plain password against a hashed password.

    Args:
        plain_password: Raw password string.
        hashed_password: Argon2 hashed password.

    Returns:
        True if passwords match, False otherwise.
    """
    return pwd_context.verify(plain_password, hashed_password)


def hash_password(password: str) -> str:
    """Hash a plain password using Argon2.

    Args:
        password: Raw password string.

    Returns:
        Argon2 hashed password string.
    """
    return pwd_context.hash(password)


def create_access_token(
    data: dict[str, Any],
    expires_delta: Optional[timedelta] = None,
) -> str:
    """Create a JWT access token.

    Args:
        data: Payload dictionary (must contain "sub" for subject).
        expires_delta: Optional custom expiration duration.

    Returns:
        Encoded JWT string.
    """
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(
            minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES
        )
    to_encode.update({"exp": expire, "type": "access"})
    encoded_jwt = jwt.encode(
        to_encode,
        settings.SECRET_KEY,
        algorithm=settings.ALGORITHM,
    )
    return encoded_jwt


def create_refresh_token(
    data: dict[str, Any],
    expires_delta: Optional[timedelta] = None,
) -> str:
    """Create a JWT refresh token.

    Args:
        data: Payload dictionary.
        expires_delta: Optional custom expiration duration.

    Returns:
        Encoded JWT refresh token string.
    """
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(
            days=settings.REFRESH_TOKEN_EXPIRE_DAYS
        )
    to_encode.update({"exp": expire, "type": "refresh"})
    encoded_jwt = jwt.encode(
        to_encode,
        settings.SECRET_KEY,
        algorithm=settings.ALGORITHM,
    )
    return encoded_jwt


def decode_access_token(token: str) -> Optional[dict[str, Any]]:
    """Decode and validate a JWT access token.

    Args:
        token: JWT string.

    Returns:
        Decoded payload dict if valid, None otherwise.
    """
    try:
        payload = jwt.decode(
            token,
            settings.SECRET_KEY,
            algorithms=[settings.ALGORITHM],
        )
        if payload.get("type") != "access":
            return None
        return payload
    except JWTError:
        return None


def decode_refresh_token(token: str) -> Optional[dict[str, Any]]:
    """Decode and validate a JWT refresh token.

    Args:
        token: JWT string.

    Returns:
        Decoded payload dict if valid, None otherwise.
    """
    try:
        payload = jwt.decode(
            token,
            settings.SECRET_KEY,
            algorithms=[settings.ALGORITHM],
        )
        if payload.get("type") != "refresh":
            return None
        return payload
    except JWTError:
        return None
