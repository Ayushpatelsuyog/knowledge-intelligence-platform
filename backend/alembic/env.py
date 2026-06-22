"""
FILE: backend/alembic/env.py
PURPOSE: Alembic migration environment configuration. Connects Alembic to the SQLAlchemy async engine for database migrations.
PRD SECTION: Section 6.1 (Project Structure - alembic/)

WHAT TO BUILD:
- Configure Alembic to use the application's DATABASE_URL from app.config.settings.
- Support both offline and online migration modes.
- Auto-discover all models via Base.metadata for autogenerate support.
- Ensure migrations work with SQLAlchemy 2.0 async patterns.

KEY REQUIREMENTS:
- Must read DATABASE_URL from app.config.Settings (not hardcoded).
- target_metadata must reference app.db.base.Base.metadata.
- Online mode must create an Engine and run migrations within a connection context.
- Offline mode must use literal_binds for SQL output without a live connection.

DEPENDENCIES:
- logging.config.fileConfig, sqlalchemy.engine_from_config, sqlalchemy.pool
- alembic.context
- app.db.base.Base
- app.config.Settings

ACCEPTANCE CRITERIA:
- [ ] `alembic revision --autogenerate -m "init"` works and detects model changes.
- [ ] `alembic upgrade head` applies migrations to the configured database.
- [ ] `alembic downgrade -1` rolls back one migration.
- [ ] Offline mode (`alembic upgrade head --sql`) generates valid SQL.

TODO: Ensure this env.py works with async SQLAlchemy engines. May need async-compatible connection handling.
"""

from logging.config import fileConfig

from sqlalchemy import engine_from_config, pool

from alembic import context

# Import app Base and settings
import os
import sys

sys.path.insert(0, os.path.abspath("."))

from app.db.base import Base  # noqa: E402
from app.config import Settings  # noqa: E402

settings = Settings()

# this is the Alembic Config object, which provides
# access to the values within the .ini file in use.
config = context.config

# Interpret the config file for Python logging.
# This line sets up loggers basically.
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# add your model's MetaData object here
# for 'autogenerate' support
target_metadata = Base.metadata

# other values from the config, defined by the needs of env.py,
# can be acquired:
# my_important_option = config.get_main_option("my_important_option")
# ... etc.


def get_url() -> str:
    """Retrieve database URL from app settings."""
    return str(settings.DATABASE_URL)


def run_migrations_offline() -> None:
    """Run migrations in 'offline' mode.

    This configures the context with just a URL
    and not an Engine, though an Engine is acceptable
    here as well.  By skipping the Engine creation
    we don't even need a DBAPI to be available.

    Calls to context.execute() here emit the given string to the
    script output.
    """
    url = get_url()
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    """Run migrations in 'online' mode.

    In this scenario we need to create an Engine
    and associate a connection with the context.
    """
    configuration = config.get_section(config.config_ini_section, {})
    configuration["sqlalchemy.url"] = get_url()
    connectable = engine_from_config(
        configuration,
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata,
        )

        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
