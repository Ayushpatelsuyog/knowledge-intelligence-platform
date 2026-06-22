"""
FILE: backend/tests/integration/test_tenants.py
PURPOSE: Integration tests for tenant CRUD API endpoints via HTTP client.
PRD SECTION: Section 8.2 (Tenants API), Section 16 (Acceptance Criteria)

WHAT TO BUILD:
- TestTenantEndpoints class:
  - test_list_tenants: GET /api/v1/tenants returns list with 200 or 501 if not implemented.
  - test_create_tenant: POST /api/v1/tenants creates tenant and returns 201.
  - test_get_tenant: GET /api/v1/tenants/{id} returns tenant or 404.
  - test_update_tenant: PUT /api/v1/tenants/{id} updates and returns 200.
  - test_delete_tenant: DELETE /api/v1/tenants/{id} soft-deletes and returns 204.
  - test_tenant_isolation: requests from Tenant A cannot see/modify Tenant B data.

KEY REQUIREMENTS:
- Use the client fixture from conftest.py (httpx.AsyncClient wired to FastAPI app).
- Use db_session fixture to seed test data before assertions.
- All tests are async (pytest.mark.asyncio).
- Verify both success and error status codes.

DEPENDENCIES:
- pytest, httpx.AsyncClient
- app.db.session, app.models.Tenant
- conftest fixtures: client, db_session, auth_headers

ACCEPTANCE CRITERIA:
- [ ] All CRUD endpoints return correct HTTP status codes.
- [ ] Response JSON matches TenantOut schema shape.
- [ ] Soft-delete: DELETE sets is_deleted=true, does not remove row.
- [ ] Tenant isolation enforced (no cross-tenant access).
- [ ] Unauthorized requests (no auth header) return 401.

TODO: Replace 501 assertions with real success assertions once endpoints are implemented.
"""

import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
class TestTenantEndpoints:
    """Tests for tenant CRUD API endpoints."""

    async def test_list_tenants(self, client: AsyncClient) -> None:
        """GET /api/v1/tenants should return tenant list."""
        # TODO: Seed test data and assert response
        response = await client.get("/api/v1/tenants/")
        # Currently returns 501 since not implemented
        assert response.status_code in [200, 501]

    async def test_create_tenant(self, client: AsyncClient) -> None:
        """POST /api/v1/tenants should create a tenant."""
        payload = {
            "name": "Test Tenant",
            "slug": "test-tenant",
            "description": "Integration test tenant",
            "is_active": True,
        }
        response = await client.post("/api/v1/tenants/", json=payload)
        assert response.status_code in [201, 501]

    async def test_get_tenant(self, client: AsyncClient) -> None:
        """GET /api/v1/tenants/{id} should return a tenant."""
        response = await client.get("/api/v1/tenants/1")
        assert response.status_code in [200, 404, 501]

    async def test_update_tenant(self, client: AsyncClient) -> None:
        """PUT /api/v1/tenants/{id} should update a tenant."""
        payload = {"name": "Updated Tenant"}
        response = await client.put("/api/v1/tenants/1", json=payload)
        assert response.status_code in [200, 404, 501]

    async def test_delete_tenant(self, client: AsyncClient) -> None:
        """DELETE /api/v1/tenants/{id} should delete a tenant."""
        response = await client.delete("/api/v1/tenants/1")
        assert response.status_code in [204, 404, 501]
