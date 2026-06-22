"""
FILE: backend/tests/unit/test_auth.py
PURPOSE: Unit tests for authentication core: password hashing, JWT creation/verification, and token validation.
PRD SECTION: Section 13.1 (Authentication), Section 16 (Acceptance Criteria)

WHAT TO BUILD:
- TestPasswordSecurity class:
  - test_hash_and_verify_password: plain password hashes and verifies correctly with Argon2id.
  - test_verify_wrong_password: wrong password fails verification.
  - test_password_hash_is_not_plaintext: hash is not equal to plaintext.
- TestJWTSecurity class:
  - test_create_and_decode_access_token: access token encodes/decodes user claims.
  - test_create_and_decode_refresh_token: refresh token encodes/decodes with type="refresh".
  - test_decode_invalid_token: garbage/invalid token returns None (no exception).
  - test_expired_token: expired token is rejected.
  - test_tampered_token: modified token payload is rejected.

KEY REQUIREMENTS:
- All tests are synchronous (no DB, no external services).
- Use the actual app.core.security functions (not mocked).
- Test edge cases: empty strings, unicode, very long passwords.

DEPENDENCIES:
- pytest
- app.core.security (create_access_token, create_refresh_token, decode_access_token, decode_refresh_token, hash_password, verify_password)

ACCEPTANCE CRITERIA:
- [ ] All tests pass independently.
- [ ] Wrong passwords never verify.
- [ ] Invalid/expired/tampered tokens return None (safe failure).
- [ ] Password hash includes salt (different hashes for same password on different calls).
- [ ] Test suite runs in under 1 second.

TODO: Add tests for expired tokens and tampered tokens. Add edge case tests.
"""

import pytest

from app.core.security import (
    create_access_token,
    create_refresh_token,
    decode_access_token,
    decode_refresh_token,
    hash_password,
    verify_password,
)


class TestPasswordSecurity:
    """Tests for password hashing and verification."""

    def test_hash_and_verify_password(self) -> None:
        """Password should hash and verify correctly."""
        plain = "SecureP@ssw0rd"
        hashed = hash_password(plain)
        assert verify_password(plain, hashed) is True

    def test_verify_wrong_password(self) -> None:
        """Wrong password should fail verification."""
        plain = "SecureP@ssw0rd"
        hashed = hash_password(plain)
        assert verify_password("wrongpassword", hashed) is False


class TestJWTSecurity:
    """Tests for JWT creation and verification."""

    def test_create_and_decode_access_token(self) -> None:
        """Access token should encode and decode successfully."""
        data = {"sub": "user-123"}
        token = create_access_token(data)
        payload = decode_access_token(token)
        assert payload is not None
        assert payload["sub"] == "user-123"
        assert payload["type"] == "access"

    def test_create_and_decode_refresh_token(self) -> None:
        """Refresh token should encode and decode successfully."""
        data = {"sub": "user-123"}
        token = create_refresh_token(data)
        payload = decode_refresh_token(token)
        assert payload is not None
        assert payload["sub"] == "user-123"
        assert payload["type"] == "refresh"

    def test_decode_invalid_token(self) -> None:
        """Invalid token should return None."""
        assert decode_access_token("not.a.valid.token") is None
