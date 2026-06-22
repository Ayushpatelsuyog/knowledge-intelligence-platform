"""
FILE: backend/app/config.py
PURPOSE: Pydantic Settings class loading all environment variables for AKIP multi-tenant SaaS backend.
PRD SECTION: Section 6.2 (Environment Variables / .env.example)

WHAT TO BUILD:
- A single `Settings(BaseSettings)` class that maps every environment variable defined in PRD Section 6.2.
- Fields must cover: Application (APP_NAME, APP_ENV, DEBUG, SECRET_KEY, ACCESS_TOKEN_EXPIRE_MINUTES, REFRESH_TOKEN_EXPIRE_DAYS), Database (DATABASE_URL), Redis (REDIS_URL, REDIS_HOST, REDIS_PORT, REDIS_DB), RabbitMQ (RABBITMQ_URL, RABBITMQ_HOST, RABBITMQ_PORT, RABBITMQ_USER, RABBITMQ_PASS), Qdrant (QDRANT_URL, QDRANT_HOST, QDRANT_PORT, QDRANT_API_KEY, QDRANT_COLLECTION), Neo4j (NEO4J_URI, NEO4J_HOST, NEO4J_PORT, NEO4J_USER, NEO4J_PASSWORD), MinIO (MINIO_ENDPOINT, MINIO_ACCESS_KEY, MINIO_SECRET_KEY, MINIO_BUCKET, MINIO_USE_SSL), LLM/OCR (LLM_PROVIDER, LLM_MODEL, LLM_API_BASE, LLM_API_KEY, EMBEDDING_MODEL, EMBEDDING_API_BASE, GEMINI_API_KEY), and CORS/Logging.
- `CORS_ORIGINS_LIST` property parsing comma-separated string into list.
- `DEBUG` validator coercing string values ("true", "1", "yes", "on") to bool.

KEY REQUIREMENTS:
- Load from `.env` file with `SettingsConfigDict`.
- `extra="ignore"` to tolerate extra env vars.
- Provide sensible defaults for local development (localhost URLs, default ports).
- Export a singleton `settings` instance.

DATA MODELS / SCHEMAS: None.

DEPENDENCIES: pydantic (Field, field_validator), pydantic_settings (BaseSettings, SettingsConfigDict)

ACCEPTANCE CRITERIA:
- [ ] All PRD Section 6.2 env vars declared as typed fields.
- [ ] `settings.CORS_ORIGINS_LIST` returns list of strings.
- [ ] `settings.DEBUG` bool coercion works for strings and booleans.
- [ ] Singleton `settings = Settings()` exported at module level.
- [ ] Missing required env vars in production raise clear errors.

TODO: Replace all stub code below with full working implementation.
"""

"""Application configuration using Pydantic Settings."""

from typing import Any, List

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # Application
    APP_NAME: str = "Platform Backend"
    APP_ENV: str = "development"
    DEBUG: bool = False
    SECRET_KEY: str = Field(default="change-me-in-prod-32-chars-long", min_length=16)
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7
    ALGORITHM: str = "HS256"

    # Database
    DATABASE_URL: str = "mysql+aiomysql://user:pass@localhost:3306/db"

    # Redis
    REDIS_URL: str = "redis://localhost:6379/0"
    REDIS_HOST: str = "localhost"
    REDIS_PORT: int = 6379
    REDIS_DB: int = 0

    # RabbitMQ
    RABBITMQ_URL: str = "amqp://guest:guest@localhost:5672/"
    RABBITMQ_HOST: str = "localhost"
    RABBITMQ_PORT: int = 5672
    RABBITMQ_USER: str = "guest"
    RABBITMQ_PASS: str = "guest"

    # Qdrant
    QDRANT_URL: str = "http://localhost:6333"
    QDRANT_HOST: str = "localhost"
    QDRANT_PORT: int = 6333
    QDRANT_API_KEY: str = ""

    # Neo4j
    NEO4J_URI: str = "bolt://localhost:7687"
    NEO4J_HOST: str = "localhost"
    NEO4J_PORT: int = 7687
    NEO4J_USER: str = "neo4j"
    NEO4J_PASSWORD: str = "neo4jpass"

    # MinIO
    MINIO_ENDPOINT: str = "localhost:9000"
    MINIO_ACCESS_KEY: str = "minioadmin"
    MINIO_SECRET_KEY: str = "minioadmin"
    MINIO_BUCKET: str = "app-documents"
    MINIO_SECURE: bool = False

    # OpenAI / LLM
    OPENAI_API_KEY: str = ""
    OPENAI_MODEL: str = "gpt-4-turbo-preview"
    OPENAI_EMBEDDING_MODEL: str = "text-embedding-3-small"

    # OCR
    GEMINI_API_KEY: str = ""
    TESSERACT_PATH: str = ""

    # CORS
    CORS_ORIGINS: str = "http://localhost:3000"

    # Logging
    LOG_LEVEL: str = "INFO"

    @field_validator("DEBUG", mode="before")
    @classmethod
    def _parse_debug(cls, v: Any) -> bool:
        """Coerce DEBUG env value to bool safely."""
        if isinstance(v, bool):
            return v
        if isinstance(v, str):
            return v.lower() in ("true", "1", "yes", "on")
        return bool(v)

    @property
    def CORS_ORIGINS_LIST(self) -> List[str]:
        """Parse CORS_ORIGINS into a list."""
        return [origin.strip() for origin in self.CORS_ORIGINS.split(",")]


settings = Settings()
