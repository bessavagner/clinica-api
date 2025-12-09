# Initialize Alembic

## Description

Set up Alembic for database migrations, integrating it with SQLModel metadata to enable automatic migration generation and database schema versioning.

## Type

- [x] Task
- [ ] Bug Report
- [ ] Feature Request
- [ ] Enhancement
- [ ] Documentation
- [ ] Performance
- [ ] Security
- [ ] Refactoring
- [ ] Question

## Priority

- [x] High (should be addressed soon)
- [ ] Critical (blocks development/production)
- [ ] Medium (plan to address)
- [ ] Low (nice to have)

## Current Behavior

No migration system exists. Database schema changes would need to be applied manually.

## Expected Behavior

Alembic fully configured and integrated with:
- `alembic/` directory structure created
- `alembic/env.py` configured to use SQLModel metadata
- Database URL loaded from environment variables
- Integration with all SQLModel models
- Ready to generate and apply migrations

## Implementation Steps

### Step 1: Initialize Alembic

```bash
# Initialize Alembic in the project
# This creates the alembic/ directory structure
uv run alembic init alembic
```

### Step 2: Configure `alembic/env.py`

Update `alembic/env.py` to integrate with SQLModel:

```python
"""
Alembic environment configuration.
Integrates Alembic with SQLModel metadata for automatic migration generation.
"""
from logging.config import fileConfig
from sqlalchemy import engine_from_config
from sqlalchemy import pool
from alembic import context

# Import SQLModel metadata and all models
from sqlmodel import SQLModel
from app.db.engine import engine
# Import all models so SQLModel.metadata includes them
from app.models import paciente, medico, especialidade, agendamento  # noqa: F401

# This is the Alembic Config object
config = context.config

# Interpret the config file for Python logging
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# Set target_metadata to SQLModel.metadata
# This allows Alembic to detect model changes
target_metadata = SQLModel.metadata


def run_migrations_online() -> None:
    """
    Run migrations in 'online' mode.
    
    Creates an Engine and associates a connection with the context.
    """
    connectable = engine_from_config(
        config.get_section(config.config_ini_section, {}),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata,
            compare_type=True,  # Compare column types, not just names
        )

        with context.begin_transaction():
            context.run_migrations()


run_migrations_online()
```

### Step 3: Update `alembic/env.py` to load database URL from settings

Add this to `env.py` before `run_migrations_online()`:

```python
# Add this to env.py before run_migrations_online()
from app.core.config import settings

# Override sqlalchemy.url from settings
config.set_main_option("sqlalchemy.url", settings.database_url)
```

## Acceptance Criteria

- [ ] Alembic initialized with `uv run alembic init alembic`
- [ ] `alembic/` directory structure created
- [ ] `alembic/env.py` updated to import SQLModel metadata
- [ ] All models imported in `env.py` (paciente, medico, especialidade, agendamento)
- [ ] `target_metadata = SQLModel.metadata` set
- [ ] Database URL loaded from settings
- [ ] `run_migrations_online()` function configured
- [ ] `compare_type=True` enabled for better migration detection
- [ ] Alembic can detect model changes

## Related Issues

- Depends on #012 (Model Agendamento) - all models must exist
- Blocks #015 (Create initial migration)
- Part of EPIC 4: Alembic and Database Migrations

## Labels

`task`, `epic-4`, `database`, `alembic`, `migrations`, `priority: high`

## References

- [Alembic Tutorial](https://alembic.sqlalchemy.org/en/latest/tutorial.html)
- [Alembic with SQLModel](https://sqlmodel.tiangolo.com/tutorial/alembic/)
- [Alembic Environment Configuration](https://alembic.sqlalchemy.org/en/latest/tutorial.html#editing-the-ini-file)

