"""
FILE: backend/app/cache/__init__.py
PURPOSE: Package initializer for the Redis cache layer.

PRD SECTION REFERENCE: Section 4.2 - Technology Stack (Redis); Section 5.1 - Tenant Isolation Model

WHAT TO BUILD:
- This package contains the Redis async client for caching, sessions, job state, and rate limiting.
- All cache keys should include tenant scope where applicable.

KEY REQUIREMENTS:
- Redis is used for session storage, job state caching, rate limiting, and pub/sub for job progress.
- Keys should be namespaced (e.g., "tenant:{tenant_id}:job:{job_id}:state").
- Serialization helpers (JSON) should be provided for complex values.

DATA MODELS / SCHEMAS USED:
- Cache key patterns: session:{token}, tenant:{tenant_id}:job:{job_id}:progress, rate_limit:{tenant_id}:{user_id}:{endpoint}

DEPENDENCIES (already present in package):
- app.cache.redis_client.RedisClient

ACCEPTANCE CRITERIA:
- [ ] Package imports do not fail.
- [ ] RedisClient is importable.

TODO: Replace all stub code below with full working implementation.
"""

"""Platform cache package."
