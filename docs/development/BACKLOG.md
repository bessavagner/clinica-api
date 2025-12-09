# Project Backlog — Clinic Appointment Management API

Stack: **FastAPI + SQLModel + PostgreSQL + Alembic + Pytest (sync) + uv**

---

## 0. Official References (for constant consultation)

* **FastAPI Official Documentation**: [FastAPI Tutorial](https://fastapi.tiangolo.com/tutorial/) - Complete guide including project structure, dependency injection, and best practices.
* **SQLModel Documentation**: [SQLModel Tutorial](https://sqlmodel.tiangolo.com/tutorial/) - SQLModel + FastAPI integration, relationships, and session management.
* **SQLModel Relationships**: [SQLModel Relationships Guide](https://sqlmodel.tiangolo.com/tutorial/relationship-attributes/) - Using `Relationship`, `back_populates`, and reading/creating relationships.
* **FastAPI + SQL Databases**: [FastAPI SQL Databases](https://fastapi.tiangolo.com/tutorial/sql-databases/) - General concepts and session pattern.
* **Alembic Documentation**: [Alembic Tutorial](https://alembic.sqlalchemy.org/en/latest/tutorial.html) - Integration with SQLModel metadata and migration workflows.
* **Pytest Documentation**: [Pytest Official Docs](https://docs.pytest.org/) - Testing best practices and fixtures.
* **uv Package Manager**: [uv Documentation](https://docs.astral.sh/uv/) - Python project management, virtual environments, and dependency management.
* **python-dotenv**: [python-dotenv Documentation](https://github.com/theskumar/python-dotenv) - Environment variable management.
* **Pre-commit Hooks**: [Pre-commit Framework](https://pre-commit.com/) - Git hooks for code quality checks.

---

## EPIC 1 — Repository Bootstrap and Basic Infrastructure

### T1.1 — Create repository and project conventions

* **Objective**: Have a Git repository ready for collaboration (branches, PRs, issues).
* **Checklist**:
  * Create repository `clinica-api`.
  * Add `.gitignore` for Python (venv, `__pycache__`, `.env`, etc.).
  * Define branch/PR convention in README (e.g., `feature/...`, `fix/...`).
  * Set up GitHub repository with branch protection rules (if applicable).

### T1.2 — Initialize project with `uv` and configure Python environment

* **Objective**: Reproducible environment with FastAPI, SQLModel, PostgreSQL, Alembic, Pytest using `uv`.
* **Prerequisites**: Install `uv` (see [uv installation guide](https://docs.astral.sh/uv/getting-started/installation/)).

**Step 1: Initialize project with uv**

```bash
# Initialize a new Python project with uv
uv init clinica-api
cd clinica-api

# This creates a pyproject.toml file with project metadata
```

**Step 2: Add dependencies using uv**

```bash
# Add main dependencies
uv add fastapi uvicorn[standard]
uv add sqlmodel psycopg[binary]
uv add alembic
uv add pytest httpx

# Add development dependencies
uv add --dev python-dotenv
uv add --dev ruff black mypy
uv add --dev pre-commit

# This automatically updates pyproject.toml and creates/updates uv.lock
```

**Step 3: Create virtual environment and install dependencies**

```bash
# uv automatically manages the virtual environment
# Sync dependencies (creates .venv if needed and installs all packages)
uv sync

# Activate the virtual environment (if needed for manual commands)
source .venv/bin/activate  # Linux/Mac
# .venv\Scripts\activate  # Windows
```

**Note**: `uv` handles virtual environment creation and dependency management automatically. The `uv sync` command ensures all dependencies from `uv.lock` are installed.

### T1.3 — Configure environment variables with python-dotenv

* **Objective**: Use environment variables for all configuration, avoiding hard-coded values.

**Step 1: Create `.env.example` file**

```bash
# Database configuration
DATABASE_URL=postgresql+psycopg://clinica:clinica@localhost:5432/clinica_db

# API configuration
API_TITLE=Clinic API
API_VERSION=0.1.0
API_PREFIX=/api
API_V1_PREFIX=/api/v1

# Server configuration
HOST=0.0.0.0
PORT=8000
DEBUG=false

# Health check endpoint
HEALTH_CHECK_PATH=/health
```

**Step 2: Create `.env` file (gitignored)**

```bash
# Copy from .env.example and fill with actual values
cp .env.example .env
```

**Step 3: Update `.gitignore`**

```text
# Environment variables
.env
.env.local
.env.*.local

# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
.venv/
venv/
ENV/
env/

# IDE
.vscode/
.idea/
*.swp
*.swo

# Testing
.pytest_cache/
.coverage
htmlcov/

# Alembic
alembic/versions/*.pyc
```

### T1.4 — Configure code quality tools (ruff, black, mypy) and pre-commit hooks

* **Objective**: Enforce code quality and formatting standards automatically.

**Step 1: Configure ruff in `pyproject.toml`**

```toml
[tool.ruff]
# Enable common rule sets
select = ["E", "F", "I", "N", "W", "UP"]
ignore = []

# Line length (matches black default)
line-length = 88

# Exclude common directories
exclude = [
    ".git",
    "__pycache__",
    ".venv",
    "venv",
    "alembic/versions",
]

[tool.ruff.per-file-ignores]
# Allow long lines in tests
"tests/**/*.py" = ["E501"]
```

**Step 2: Configure black in `pyproject.toml`**

```toml
[tool.black]
line-length = 88
target-version = ['py311']
include = '\.pyi?$'
```

**Step 3: Configure mypy in `pyproject.toml`**

```toml
[tool.mypy]
python_version = "3.11"
warn_return_any = true
warn_unused_configs = true
disallow_untyped_defs = false
ignore_missing_imports = true

# Exclude alembic versions from type checking
exclude = [
    "alembic/versions/.*",
]
```

**Step 4: Set up pre-commit hooks**

**Create `.pre-commit-config.yaml`:**

```yaml
repos:
  # General file checks
  - repo: https://github.com/pre-commit/pre-commit-hooks
    rev: v4.5.0
    hooks:
      - id: trailing-whitespace
      - id: end-of-file-fixer
      - id: check-yaml
      - id: check-added-large-files
      - id: check-json
      - id: check-toml

  # Ruff for linting
  - repo: https://github.com/astral-sh/ruff-pre-commit
    rev: v0.1.9
    hooks:
      - id: ruff
        args: [--fix, --exit-non-zero-on-fix]

  # Black for formatting
  - repo: https://github.com/psf/black
    rev: 24.2.0
    hooks:
      - id: black
        language_version: python3.11

  # MyPy for type checking
  - repo: https://github.com/pre-commit/mirrors-mypy
    rev: v1.8.0
    hooks:
      - id: mypy
        additional_dependencies: [types-all]
        args: [--ignore-missing-imports]
```

**Install pre-commit hooks:**

```bash
# Install pre-commit hooks
uv run pre-commit install

# Test the hooks
uv run pre-commit run --all-files
```

**Step 5: Add validation script**

**Create `scripts/validate.sh` (or `scripts/validate.py`):**

```bash
#!/bin/bash
# Validation script to run before commits

set -e

echo "Running ruff..."
uv run ruff check .

echo "Running black check..."
uv run black --check .

echo "Running mypy..."
uv run mypy app tests

echo "Running tests..."
uv run pytest

echo "All checks passed!"
```

**Make it executable:**

```bash
chmod +x scripts/validate.sh
```

**Add to `pyproject.toml` scripts section:**

```toml
[project.scripts]
validate = "scripts.validate:main"  # If using Python script
```

### T1.5 — Define initial folder structure

* **Objective**: Have a structure oriented to layers (API / domain / persistence / tests).

**Suggested layout:**

```text
clinica-api/
  app/
    api/
      __init__.py
      v1/
        __init__.py
        pacientes.py
        medicos.py
        especialidades.py
        agendamentos.py
    core/
      __init__.py
      config.py          # Settings with environment variables
      constants.py       # Constants loaded from env vars
    db/
      __init__.py
      engine.py          # Database engine creation
      session.py          # Session dependency for FastAPI
    models/
      __init__.py
      base.py            # Base model with timestamps
      paciente.py
      medico.py
      especialidade.py
      agendamento.py
    schemas/
      __init__.py
      paciente.py
      medico.py
      especialidade.py
      agendamento.py
    services/
      __init__.py
      agendamento_service.py
    main.py              # FastAPI app instance
  alembic/
    env.py
    versions/
  tests/
    __init__.py
    conftest.py          # Pytest fixtures
    test_healthcheck.py
    api/
      test_pacientes.py
      test_medicos.py
      test_especialidades.py
      test_agendamentos.py
    services/
    db/
  scripts/
    validate.sh          # Validation script
  .env.example
  .env                  # Gitignored
  .pre-commit-config.yaml
  pyproject.toml        # Managed by uv
  uv.lock              # Lock file managed by uv
  README.md
```

**Create folder structure:**

```bash
# Create main directories
mkdir -p app/{api/v1,core,db,models,schemas,services}
mkdir -p tests/{api,services,db}
mkdir -p scripts
mkdir -p alembic/versions

# Create __init__.py files
touch app/__init__.py
touch app/api/__init__.py
touch app/api/v1/__init__.py
touch app/core/__init__.py
touch app/db/__init__.py
touch app/models/__init__.py
touch app/schemas/__init__.py
touch app/services/__init__.py
touch tests/__init__.py
touch tests/api/__init__.py
touch tests/services/__init__.py
touch tests/db/__init__.py
```

---

## EPIC 2 — FastAPI Application Configuration + SQLModel + PostgreSQL

### T2.1 — Basic FastAPI application configuration

* **Objective**: Have a `main.py` with FastAPI instance, health route, and router inclusion using environment variables.

**Example `app/core/config.py`:**

```python
"""
Application configuration using Pydantic Settings and environment variables.
All configuration values are loaded from environment variables via python-dotenv.
"""
from pydantic_settings import BaseSettings, SettingsConfigDict
from functools import lru_cache


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""
    
    # Database configuration
    database_url: str
    
    # API configuration
    api_title: str = "Clinic API"
    api_version: str = "0.1.0"
    api_prefix: str = "/api"
    api_v1_prefix: str = "/api/v1"
    
    # Server configuration
    host: str = "0.0.0.0"
    port: int = 8000
    debug: bool = False
    
    # Health check endpoint
    health_check_path: str = "/health"
    
    # Model configuration for Pydantic Settings
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,  # Allow lowercase env vars
        extra="ignore",  # Ignore extra env vars
    )


@lru_cache()
def get_settings() -> Settings:
    """
    Cached settings instance.
    Using lru_cache ensures Settings is only loaded once.
    """
    return Settings()


# Global settings instance
settings = get_settings()
```

**Example `app/core/constants.py`:**

```python
"""
Application constants loaded from environment variables.
These are commonly used strings that should not be hard-coded.
"""
from app.core.config import settings

# API routes
API_PREFIX = settings.api_prefix
API_V1_PREFIX = settings.api_v1_prefix
HEALTH_CHECK_PATH = settings.health_check_path

# API tags for OpenAPI documentation
TAG_HEALTH = "health"
TAG_PACIENTES = "pacientes"
TAG_MEDICOS = "medicos"
TAG_ESPECIALIDADES = "especialidades"
TAG_AGENDAMENTOS = "agendamentos"
```

**Example `app/main.py`:**

```python
"""
Main FastAPI application entry point.
Configures the FastAPI app instance, includes routers, and sets up middleware.
"""
from fastapi import FastAPI
from app.core.config import settings
from app.core.constants import (
    API_V1_PREFIX,
    HEALTH_CHECK_PATH,
    TAG_HEALTH,
    TAG_PACIENTES,
    TAG_MEDICOS,
    TAG_ESPECIALIDADES,
    TAG_AGENDAMENTOS,
)
from app.api.v1 import pacientes, medicos, especialidades, agendamentos

# Create FastAPI instance with configuration from environment variables
app = FastAPI(
    title=settings.api_title,
    version=settings.api_version,
    debug=settings.debug,
)

# Health check endpoint - uses constant from environment configuration
@app.get(HEALTH_CHECK_PATH, tags=[TAG_HEALTH])
def healthcheck():
    """
    Health check endpoint to verify API is running.
    Returns a simple status object.
    """
    return {"status": "ok"}

# Include API routers with prefix from environment variables
# Each router handles a specific domain (pacientes, medicos, etc.)
app.include_router(
    pacientes.router,
    prefix=API_V1_PREFIX,
    tags=[TAG_PACIENTES],
)
app.include_router(
    medicos.router,
    prefix=API_V1_PREFIX,
    tags=[TAG_MEDICOS],
)
app.include_router(
    especialidades.router,
    prefix=API_V1_PREFIX,
    tags=[TAG_ESPECIALIDADES],
)
app.include_router(
    agendamentos.router,
    prefix=API_V1_PREFIX,
    tags=[TAG_AGENDAMENTOS],
)
```

**Note**: Install `pydantic-settings` if not already included:

```bash
uv add pydantic-settings
```

### T2.2 — Configure SQLModel engine and session for PostgreSQL

* **Objective**: Create engine and session helper (pattern "one session per request") using environment variables.

**Example `app/db/engine.py`:**

```python
"""
Database engine configuration for SQLModel/PostgreSQL.
The engine is created using the database URL from environment variables.
"""
from sqlmodel import create_engine
from app.core.config import settings

# Create database engine using connection string from environment variables
# echo=True can be enabled in development to see SQL queries in logs
engine = create_engine(
    settings.database_url,
    echo=settings.debug,  # Log SQL queries when debug mode is enabled
    pool_pre_ping=True,  # Verify connections before using them
    pool_size=5,  # Number of connections to maintain in the pool
    max_overflow=10,  # Maximum number of connections beyond pool_size
)
```

**Example `app/db/session.py`:**

```python
"""
Database session management for FastAPI.
Provides a dependency function that creates a database session per request.
The session is automatically closed after the request completes.
"""
from contextlib import contextmanager
from typing import Iterator
from sqlmodel import Session
from app.db.engine import engine


@contextmanager
def get_session() -> Iterator[Session]:
    """
    Context manager that yields a database session.
    
    Usage:
        with get_session() as session:
            # Use session for database operations
            result = session.exec(select(Model)).all()
    
    The session is automatically closed when exiting the context.
    """
    with Session(engine) as session:
        yield session


def get_db() -> Iterator[Session]:
    """
    FastAPI dependency function for database sessions.
    
    This function can be used as a dependency in FastAPI route handlers:
    
    @router.get("/items")
    def get_items(session: Session = Depends(get_db)):
        # Use session for database operations
        return session.exec(select(Item)).all()
    
    FastAPI will automatically manage the session lifecycle.
    """
    with get_session() as session:
        yield session
```

---

## EPIC 3 — Domain Modeling with SQLModel

### T3.1 — Define base model (id, optional timestamps)

**Example `app/models/base.py`:**

```python
"""
Base model with common fields for all database tables.
Provides id, created_at, and updated_at fields that can be inherited.
"""
from datetime import datetime
from typing import Optional
from sqlmodel import SQLModel, Field


class TimestampedModel(SQLModel):
    """
    Base model with timestamp fields.
    
    All models that need timestamps should inherit from this class.
    Provides created_at (automatically set on creation) and updated_at
    (manually updated when record changes).
    """
    created_at: datetime = Field(
        default_factory=datetime.utcnow,
        nullable=False,
        description="Timestamp when the record was created",
    )
    updated_at: Optional[datetime] = Field(
        default=None,
        nullable=True,
        description="Timestamp when the record was last updated",
    )
```

### T3.2 — Model `Especialidade` (Specialty)

**Example `app/models/especialidade.py`:**

```python
"""
Especialidade (Specialty) model.
Represents medical specialties that doctors can have.
"""
from typing import Optional, List, TYPE_CHECKING
from sqlmodel import SQLModel, Field, Relationship

# Use TYPE_CHECKING to avoid circular imports
# The actual import happens at runtime, not during type checking
if TYPE_CHECKING:
    from app.models.medico import Medico


class EspecialidadeBase(SQLModel):
    """
    Base schema for Especialidade (Specialty).
    
    Contains fields that are common to both creation and reading.
    This is a Pydantic model (not a database table) used for validation.
    """
    nome: str = Field(
        index=True,  # Create database index for faster searches
        nullable=False,
        max_length=100,
        description="Name of the medical specialty",
    )


class Especialidade(EspecialidadeBase, table=True):
    """
    Especialidade (Specialty) database model.
    
    This is both a SQLModel table model and a Pydantic model.
    When table=True, SQLModel creates a database table for this model.
    
    Relationships:
    - medicos: List of Medico objects that have this specialty
    """
    id: Optional[int] = Field(
        default=None,
        primary_key=True,
        description="Primary key identifier",
    )

    # Relationship: one specialty can have many doctors
    # back_populates creates bidirectional relationship
    medicos: List["Medico"] = Relationship(
        back_populates="especialidade",
        sa_relationship_kwargs={"lazy": "selectin"},  # Load related objects efficiently
    )
```

### T3.3 — Model `Medico` (Doctor)

**Example `app/models/medico.py`:**

```python
"""
Medico (Doctor) model.
Represents doctors in the clinic system.
Each doctor belongs to one specialty and can have many appointments.
"""
from typing import Optional, List, TYPE_CHECKING
from sqlmodel import SQLModel, Field, Relationship
from app.models.especialidade import Especialidade

if TYPE_CHECKING:
    from app.models.agendamento import Agendamento


class MedicoBase(SQLModel):
    """
    Base schema for Medico (Doctor).
    
    Contains fields for creating and updating a doctor.
    CRM (Conselho Regional de Medicina) is unique per doctor.
    """
    nome: str = Field(
        nullable=False,
        max_length=150,
        description="Doctor's full name",
    )
    crm: str = Field(
        nullable=False,
        unique=True,  # Ensure no duplicate CRM numbers
        max_length=20,
        description="Medical license number (CRM)",
    )


class Medico(MedicoBase, table=True):
    """
    Medico (Doctor) database model.
    
    Relationships:
    - especialidade: The specialty this doctor belongs to
    - agendamentos: List of appointments for this doctor
    """
    id: Optional[int] = Field(
        default=None,
        primary_key=True,
        description="Primary key identifier",
    )
    especialidade_id: int = Field(
        foreign_key="especialidade.id",  # Foreign key to especialidade table
        nullable=False,
        description="Reference to the doctor's specialty",
    )

    # Relationship: many doctors belong to one specialty
    especialidade: Optional[Especialidade] = Relationship(
        back_populates="medicos",
        sa_relationship_kwargs={"lazy": "selectin"},
    )
    
    # Relationship: one doctor can have many appointments
    agendamentos: List["Agendamento"] = Relationship(
        back_populates="medico",
        sa_relationship_kwargs={"lazy": "selectin"},
    )
```

### T3.4 — Model `Paciente` (Patient)

**Example `app/models/paciente.py`:**

```python
"""
Paciente (Patient) model.
Represents patients in the clinic system.
Each patient can have many appointments.
"""
from typing import Optional, List, TYPE_CHECKING
from datetime import date
from sqlmodel import SQLModel, Field, Relationship

if TYPE_CHECKING:
    from app.models.agendamento import Agendamento


class PacienteBase(SQLModel):
    """
    Base schema for Paciente (Patient).
    
    Contains fields for creating and updating a patient.
    All fields except nome are optional to allow partial registration.
    """
    nome: str = Field(
        nullable=False,
        max_length=150,
        description="Patient's full name",
    )
    data_nascimento: Optional[date] = Field(
        default=None,
        description="Patient's date of birth",
    )
    telefone: Optional[str] = Field(
        default=None,
        max_length=20,
        description="Patient's phone number",
    )


class Paciente(PacienteBase, table=True):
    """
    Paciente (Patient) database model.
    
    Relationships:
    - agendamentos: List of appointments for this patient
    """
    id: Optional[int] = Field(
        default=None,
        primary_key=True,
        description="Primary key identifier",
    )

    # Relationship: one patient can have many appointments
    agendamentos: List["Agendamento"] = Relationship(
        back_populates="paciente",
        sa_relationship_kwargs={"lazy": "selectin"},
    )
```

### T3.5 — Model `Agendamento` (Appointment)

**Example `app/models/agendamento.py`:**

```python
"""
Agendamento (Appointment) model.
Represents appointments between patients and doctors.
Includes status tracking and scheduling information.
"""
from typing import Optional
from datetime import datetime
from enum import Enum
from sqlmodel import SQLModel, Field, Relationship
from app.models.paciente import Paciente
from app.models.medico import Medico


class StatusAgendamento(str, Enum):
    """
    Appointment status enumeration.
    
    Using str, Enum allows the values to be stored as strings in the database
    while providing type safety and validation in Python code.
    """
    AGENDADO = "agendado"  # Scheduled but not confirmed
    CONFIRMADO = "confirmado"  # Confirmed by patient
    CANCELADO = "cancelado"  # Cancelled
    REALIZADO = "realizado"  # Completed


class AgendamentoBase(SQLModel):
    """
    Base schema for Agendamento (Appointment).
    
    Contains fields for creating and updating an appointment.
    The data_hora field is indexed for efficient querying by date/time.
    """
    data_hora: datetime = Field(
        nullable=False,
        index=True,  # Create index for faster date/time queries
        description="Date and time of the appointment",
    )
    status: StatusAgendamento = Field(
        default=StatusAgendamento.AGENDADO,
        description="Current status of the appointment",
    )
    observacoes: Optional[str] = Field(
        default=None,
        description="Additional notes or observations about the appointment",
    )


class Agendamento(AgendamentoBase, table=True):
    """
    Agendamento (Appointment) database model.
    
    Represents the relationship between a patient and a doctor at a specific time.
    
    Relationships:
    - paciente: The patient for this appointment
    - medico: The doctor for this appointment
    """
    id: Optional[int] = Field(
        default=None,
        primary_key=True,
        description="Primary key identifier",
    )
    paciente_id: int = Field(
        foreign_key="paciente.id",  # Foreign key to paciente table
        nullable=False,
        description="Reference to the patient",
    )
    medico_id: int = Field(
        foreign_key="medico.id",  # Foreign key to medico table
        nullable=False,
        description="Reference to the doctor",
    )

    # Relationship: many appointments belong to one patient
    paciente: Optional[Paciente] = Relationship(
        back_populates="agendamentos",
        sa_relationship_kwargs={"lazy": "selectin"},
    )
    
    # Relationship: many appointments belong to one doctor
    medico: Optional[Medico] = Relationship(
        back_populates="agendamentos",
        sa_relationship_kwargs={"lazy": "selectin"},
    )
```

### T3.6 — Create schemas (input/output)

**Example `app/schemas/paciente.py`:**

```python
"""
Paciente (Patient) schemas for API requests and responses.
Separates the database model from the API contract for better security and flexibility.
"""
from typing import Optional
from datetime import date
from sqlmodel import SQLModel


class PacienteCreate(SQLModel):
    """
    Schema for creating a new patient.
    
    Used as the request body in POST /pacientes/ endpoint.
    All fields except nome are optional to allow flexible registration.
    """
    nome: str = Field(description="Patient's full name")
    data_nascimento: Optional[date] = Field(
        default=None,
        description="Patient's date of birth",
    )
    telefone: Optional[str] = Field(
        default=None,
        description="Patient's phone number",
    )


class PacienteUpdate(SQLModel):
    """
    Schema for updating an existing patient.
    
    Used as the request body in PATCH /pacientes/{id} endpoint.
    All fields are optional - only provided fields will be updated.
    """
    nome: Optional[str] = Field(
        default=None,
        description="Patient's full name",
    )
    data_nascimento: Optional[date] = Field(
        default=None,
        description="Patient's date of birth",
    )
    telefone: Optional[str] = Field(
        default=None,
        description="Patient's phone number",
    )


class PacienteRead(SQLModel):
    """
    Schema for reading patient data.
    
    Used as the response model in GET endpoints.
    Includes the id field which is generated by the database.
    """
    id: int = Field(description="Patient identifier")
    nome: str = Field(description="Patient's full name")
    data_nascimento: Optional[date] = Field(
        default=None,
        description="Patient's date of birth",
    )
    telefone: Optional[str] = Field(
        default=None,
        description="Patient's phone number",
    )
```

**Note**: Similar schemas should be created for `Medico`, `Especialidade`, and `Agendamento` following the same pattern.

---

## EPIC 4 — Alembic and Database Migrations

### T4.1 — Initialize Alembic

**Basic commands:**

```bash
# Initialize Alembic in the project
# This creates the alembic/ directory structure
uv run alembic init alembic
```

**Typical `alembic/env.py` snippet:**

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

**Update `alembic.ini` to use environment variable for database URL:**

```ini
# In alembic.ini, you can reference environment variables
# Or better: use env.py to load from settings

# For now, set sqlalchemy.url in env.py instead of alembic.ini
```

**Update `alembic/env.py` to load database URL from settings:**

```python
# Add this to env.py before run_migrations_online()
from app.core.config import settings

# Override sqlalchemy.url from settings
config.set_main_option("sqlalchemy.url", settings.database_url)
```

### T4.2 — Create initial migration

```bash
# Generate migration automatically from model changes
uv run alembic revision --autogenerate -m "create core tables"

# Apply migration to database
uv run alembic upgrade head
```

---

## EPIC 5 — Service Layer and Business Rules

### T5.1 — Appointment service (conflict rule)

**Example `app/services/agendamento_service.py`:**

```python
"""
Agendamento (Appointment) service layer.
Contains business logic for appointment management, including conflict detection.
"""
from datetime import datetime
from sqlmodel import select, Session
from app.models.agendamento import Agendamento, AgendamentoBase, StatusAgendamento


class AgendamentoService:
    """
    Service class for appointment business logic.
    
    Encapsulates appointment-related operations and business rules.
    Separates business logic from API route handlers for better testability.
    """
    
    def __init__(self, session: Session) -> None:
        """
        Initialize service with a database session.
        
        Args:
            session: SQLModel database session for executing queries
        """
        self.session = session

    def _existe_conflito(
        self, medico_id: int, data_hora: datetime
    ) -> bool:
        """
        Check if there's a scheduling conflict for a doctor at a given time.
        
        A conflict exists if:
        - There's an appointment for the same doctor at the same time
        - The appointment is not cancelled
        
        Args:
            medico_id: ID of the doctor to check
            data_hora: Date and time to check for conflicts
            
        Returns:
            True if a conflict exists, False otherwise
        """
        stmt = (
            select(Agendamento)
            .where(Agendamento.medico_id == medico_id)
            .where(Agendamento.data_hora == data_hora)
            .where(Agendamento.status != StatusAgendamento.CANCELADO)
        )
        # Return True if any appointment matches the criteria
        return self.session.exec(stmt).first() is not None

    def criar_agendamento(
        self,
        agendamento: AgendamentoBase,
        paciente_id: int,
        medico_id: int
    ) -> Agendamento:
        """
        Create a new appointment with conflict validation.
        
        Business rules:
        - Cannot create appointment if doctor already has one at the same time
        - Automatically sets status to AGENDADO if not specified
        
        Args:
            agendamento: Appointment data (date, time, status, observations)
            paciente_id: ID of the patient
            medico_id: ID of the doctor
            
        Returns:
            Created Agendamento object with database-generated ID
            
        Raises:
            ValueError: If there's a scheduling conflict
        """
        # Check for conflicts before creating
        if self._existe_conflito(medico_id, agendamento.data_hora):
            raise ValueError(
                f"Horário já ocupado para este médico: {agendamento.data_hora}"
            )

        # Create new appointment instance
        novo = Agendamento(
            **agendamento.model_dump(),  # Copy fields from base schema
            paciente_id=paciente_id,
            medico_id=medico_id,
        )
        
        # Add to session and commit
        self.session.add(novo)
        self.session.commit()
        self.session.refresh(novo)  # Refresh to get database-generated fields
        
        return novo
```

---

## EPIC 6 — API Endpoints (v1)

### T6.1 — Specialty endpoints

**Outline of `app/api/v1/especialidades.py`:**

```python
"""
Especialidade (Specialty) API endpoints.
Handles CRUD operations for medical specialties.
"""
from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select
from app.db.session import get_db
from app.core.constants import TAG_ESPECIALIDADES, API_V1_PREFIX
from app.models.especialidade import Especialidade
from app.schemas.especialidade import EspecialidadeCreate, EspecialidadeRead

# Create router with tag for OpenAPI documentation
router = APIRouter(
    tags=[TAG_ESPECIALIDADES],
    prefix="/especialidades",  # Will be combined with API_V1_PREFIX in main.py
)


@router.get("/", response_model=List[EspecialidadeRead])
def listar_especialidades(session: Session = Depends(get_db)):
    """
    List all medical specialties.
    
    Returns:
        List of all specialties in the database
    """
    stmt = select(Especialidade)
    return session.exec(stmt).all()


@router.post(
    "/",
    response_model=EspecialidadeRead,
    status_code=status.HTTP_201_CREATED,
)
def criar_especialidade(
    payload: EspecialidadeCreate,
    session: Session = Depends(get_db),
):
    """
    Create a new medical specialty.
    
    Args:
        payload: Specialty data (name)
        session: Database session (injected by FastAPI)
        
    Returns:
        Created specialty with database-generated ID
        
    Raises:
        HTTPException: If specialty with same name already exists
    """
    # Validate payload and create model instance
    espec = Especialidade.model_validate(payload)
    
    # Add to database
    session.add(espec)
    session.commit()
    session.refresh(espec)
    
    return espec
```

### T6.2 — Patient and Doctor endpoints

* **CRUD operations** (Create, Read, Update, Delete).
* **Optional filtering** by name (query parameter `nome`).
* **Pagination** support (to be implemented in EPIC 9).
* **Follow same pattern** as especialidades endpoints.

### T6.3 — Appointment endpoints

* `POST /agendamentos/` using `AgendamentoService` for conflict validation.
* `GET /agendamentos/` with filters (`medico_id`, `paciente_id`, `data_inicio`, `data_fim`, `status`).
* `PATCH /agendamentos/{id}/status` to change status.
* `GET /agendamentos/{id}` to get a specific appointment.
* `DELETE /agendamentos/{id}` to cancel an appointment (soft delete by setting status to CANCELADO).

---

## EPIC 7 — Automated Testing with Pytest

### T7.1 — Basic Pytest configuration

**Example `pytest.ini`:**

```ini
[pytest]
# Quiet mode - less verbose output
addopts = -q --tb=short

# Test discovery paths
testpaths = tests

# Python files and functions that are tests
python_files = test_*.py
python_functions = test_*

# Coverage configuration (if using pytest-cov)
# [tool.coverage.run]
# source = app
# omit = ["*/tests/*", "*/alembic/*"]
```

**Add pytest-cov for coverage:**

```bash
uv add --dev pytest-cov
```

### T7.2 — Database session fixture for tests

**Simplified example of `tests/conftest.py`:**

```python
"""
Pytest configuration and shared fixtures.
This file is automatically discovered by pytest and makes fixtures available to all tests.
"""
import pytest
from sqlmodel import SQLModel, create_engine, Session
from fastapi.testclient import TestClient

from app.main import app
from app.db.session import get_db


@pytest.fixture(scope="session")
def engine_test():
    """
    Create a test database engine.
    
    Uses SQLite in-memory database for fast test execution.
    Scope is 'session' so the engine is created once for all tests.
    """
    # Use SQLite in-memory database for testing
    # This is faster than PostgreSQL and doesn't require a running database server
    engine = create_engine("sqlite:///:memory:", echo=False)
    
    # Create all tables from SQLModel metadata
    SQLModel.metadata.create_all(engine)
    
    return engine


@pytest.fixture
def session(engine_test):
    """
    Create a database session for each test.
    
    Scope is 'function' so each test gets a fresh session.
    The session is automatically rolled back after each test.
    """
    with Session(engine_test) as session:
        yield session
        # Rollback any changes made during the test
        session.rollback()


@pytest.fixture
def client(session):
    """
    Create a FastAPI test client with database session override.
    
    Overrides the get_db dependency to use the test session instead of
    the production database connection.
    """
    def override_get_db():
        """
        Dependency override function.
        Yields the test session instead of creating a new one.
        """
        yield session

    # Override the dependency
    app.dependency_overrides[get_db] = override_get_db
    
    # Create test client
    with TestClient(app) as c:
        yield c
    
    # Clean up: remove the override after the test
    app.dependency_overrides.clear()
```

### T7.3 — Health check test

**Example `tests/test_healthcheck.py`:**

```python
"""
Health check endpoint tests.
Verifies that the API is running and responding correctly.
"""
from app.core.constants import HEALTH_CHECK_PATH


def test_healthcheck(client):
    """
    Test the health check endpoint.
    
    Verifies:
    - Endpoint returns 200 status code
    - Response contains expected status message
    """
    response = client.get(HEALTH_CHECK_PATH)
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
```

### T7.4 — Patient creation and reading tests

**Example `tests/api/test_pacientes.py`:**

```python
"""
Patient API endpoint tests.
Tests CRUD operations for the patient resource.
"""
from app.core.constants import API_V1_PREFIX


def test_criar_e_listar_paciente(client):
    """
    Test creating and listing a patient.
    
    Steps:
    1. Create a new patient via POST
    2. Verify patient was created with correct data
    3. List all patients via GET
    4. Verify the created patient appears in the list
    """
    # Create patient payload
    payload = {
        "nome": "Maria da Silva",
        "telefone": "85999999999",
    }
    
    # Create patient
    resp = client.post(f"{API_V1_PREFIX}/pacientes/", json=payload)
    assert resp.status_code == 201  # Created
    
    # Verify response data
    data = resp.json()
    assert data["id"] > 0  # ID should be generated
    assert data["nome"] == payload["nome"]
    assert data["telefone"] == payload["telefone"]
    
    # List all patients
    resp_list = client.get(f"{API_V1_PREFIX}/pacientes/")
    assert resp_list.status_code == 200  # OK
    
    # Verify patient appears in list
    pacientes = resp_list.json()
    assert any(p["nome"] == payload["nome"] for p in pacientes)
```

### T7.5 — Appointment conflict rule test

**Scenario:**

1. Create a doctor and a patient.
2. Create an appointment at `2025-01-01T10:00:00`.
3. Try to create another appointment with the same doctor and time.
4. Verify that the API responds with 400/422 and an appropriate error message.

**Example test:**

```python
"""
Appointment conflict detection tests.
Verifies that the business rule preventing double-booking is enforced.
"""
from datetime import datetime
from app.core.constants import API_V1_PREFIX


def test_conflito_agendamento(client):
    """
    Test that appointment conflicts are detected and prevented.
    
    Steps:
    1. Create a specialty, doctor, and patient
    2. Create an appointment for a specific time
    3. Try to create another appointment for the same doctor and time
    4. Verify the second creation fails with appropriate error
    """
    # Create specialty
    especialidade_data = {"nome": "Cardiologia"}
    resp_esp = client.post(f"{API_V1_PREFIX}/especialidades/", json=especialidade_data)
    especialidade_id = resp_esp.json()["id"]
    
    # Create doctor
    medico_data = {
        "nome": "Dr. João Silva",
        "crm": "CRM12345",
        "especialidade_id": especialidade_id,
    }
    resp_med = client.post(f"{API_V1_PREFIX}/medicos/", json=medico_data)
    medico_id = resp_med.json()["id"]
    
    # Create patient
    paciente_data = {"nome": "Maria Santos"}
    resp_pac = client.post(f"{API_V1_PREFIX}/pacientes/", json=paciente_data)
    paciente_id = resp_pac.json()["id"]
    
    # Create first appointment
    agendamento_data = {
        "data_hora": "2025-01-01T10:00:00",
        "paciente_id": paciente_id,
        "medico_id": medico_id,
    }
    resp1 = client.post(f"{API_V1_PREFIX}/agendamentos/", json=agendamento_data)
    assert resp1.status_code == 201
    
    # Try to create conflicting appointment
    resp2 = client.post(f"{API_V1_PREFIX}/agendamentos/", json=agendamento_data)
    assert resp2.status_code in [400, 422]  # Bad Request or Unprocessable Entity
    assert "conflito" in resp2.json()["detail"].lower() or "ocupado" in resp2.json()["detail"].lower()
```

---

## EPIC 8 — Documentation and Developer Experience (DX)

### T8.1 — Write README with setup instructions

* **Requirements** (Python 3.11+, PostgreSQL, uv).
* **Setup commands** using `uv`.
* **Migration workflow** (Alembic).
* **How to run tests**.
* **How to run the development server**.
* **Environment variables** setup instructions.

**Example README structure:**

```markdown
# Clinic Appointment Management API

API for managing clinic appointments, patients, doctors, and specialties.

## Requirements

- Python 3.11+
- PostgreSQL 14+
- uv (Python package manager)

## Setup

1. Install uv: https://docs.astral.sh/uv/getting-started/installation/

2. Clone the repository:
   ```bash
   git clone <repository-url>
   cd clinica-api
   ```

3. Initialize project and install dependencies:
   ```bash
   uv sync
   ```

4. Set up environment variables:
   ```bash
   cp .env.example .env
   # Edit .env with your database credentials
   ```

5. Run migrations:
   ```bash
   uv run alembic upgrade head
   ```

6. Start the development server:
   ```bash
   uv run uvicorn app.main:app --reload
   ```

## Development

- Run tests: `uv run pytest`
- Run linting: `uv run ruff check .`
- Format code: `uv run black .`
- Type checking: `uv run mypy app tests`
- Run all checks: `./scripts/validate.sh`

## API Documentation

Once the server is running, visit:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc
```

### T8.2 — Development scripts using uv

**Note**: Since we're using `uv`, we don't need a Makefile. Instead, we can use:

1. **uv scripts** in `pyproject.toml`:

```toml
[project.scripts]
dev = "uvicorn app.main:app --reload"
test = "pytest"
lint = "ruff check ."
format = "black ."
type-check = "mypy app tests"

# Alembic commands
migrate = "alembic revision --autogenerate -m"
upgrade = "alembic upgrade head"
downgrade = "alembic downgrade -1"
```

**Usage:**

```bash
# Run development server
uv run dev

# Run tests
uv run test

# Create migration
uv run migrate "create users table"

# Apply migrations
uv run upgrade
```

2. **Or use direct uv commands:**

```bash
# Development server
uv run uvicorn app.main:app --reload

# Tests
uv run pytest

# Linting
uv run ruff check .

# Formatting
uv run black .

# Type checking
uv run mypy app tests

# Migrations
uv run alembic revision --autogenerate -m "description"
uv run alembic upgrade head
```

---

## EPIC 9 — Authentication and Authorization

### T9.1 — JWT authentication implementation

* **Objective**: Implement JWT-based authentication for different user profiles (admin, doctor, patient).
* **Requirements**:
  * Install `python-jose[cryptography]` for JWT handling.
  * Install `passlib[bcrypt]` for password hashing.
  * Create `User` model with roles.
  * Create authentication endpoints (`/auth/login`, `/auth/register`).
  * Create dependency for protected routes.
  * Add role-based access control (RBAC).

**Example dependencies:**

```bash
uv add python-jose[cryptography] passlib[bcrypt]
```

**Example User model:**

```python
"""
User model for authentication.
Supports multiple roles: admin, doctor, patient.
"""
from typing import Optional
from sqlmodel import SQLModel, Field
from app.models.base import TimestampedModel


class Role(str, Enum):
    """User roles enumeration."""
    ADMIN = "admin"
    DOCTOR = "doctor"
    PATIENT = "patient"


class UserBase(SQLModel):
    """Base user schema."""
    email: str = Field(unique=True, index=True)
    username: str = Field(unique=True, index=True)
    role: Role = Field(default=Role.PATIENT)


class User(UserBase, TimestampedModel, table=True):
    """User database model."""
    id: Optional[int] = Field(default=None, primary_key=True)
    hashed_password: str  # Password hash, never store plain text
```

### T9.2 — Protected route dependencies

* Create `app/core/dependencies.py` with authentication dependencies.
* Create `get_current_user` dependency.
* Create `require_role` dependency for role-based access.

---

## EPIC 10 — Pagination and Ordering

### T10.1 — Implement pagination for list endpoints

* **Objective**: Add pagination support to all list endpoints (`GET /pacientes/`, `GET /medicos/`, etc.).
* **Requirements**:
  * Use query parameters: `page` (default: 1), `page_size` (default: 10, max: 100).
  * Return paginated response with metadata: `items`, `total`, `page`, `page_size`, `total_pages`.
  * Create reusable pagination utility function.

**Example pagination schema:**

```python
"""
Pagination schemas for API responses.
"""
from typing import Generic, TypeVar, List
from sqlmodel import SQLModel

T = TypeVar("T")


class PaginatedResponse(SQLModel, Generic[T]):
    """Generic paginated response schema."""
    items: List[T]
    total: int
    page: int
    page_size: int
    total_pages: int
```

### T10.2 — Implement ordering for list endpoints

* **Objective**: Add ordering support to list endpoints.
* **Requirements**:
  * Use query parameter: `order_by` (field name) and `order` (`asc` or `desc`).
  * Support ordering by multiple fields.
  * Validate order_by field exists in the model.

---

## EPIC 11 — Additional Features

### T11.1 — Convênios (Insurance Plans)

* **Objective**: Add support for insurance plans that patients can have.
* **Requirements**:
  * Create `Convenio` model.
  * Add `convenio_id` to `Paciente` model (optional foreign key).
  * Create CRUD endpoints for `Convenio`.
  * Update patient endpoints to include insurance information.

### T11.2 — Salas (Rooms)

* **Objective**: Add room management for appointments.
* **Requirements**:
  * Create `Sala` model with fields: `numero`, `descricao`, `capacidade`.
  * Add `sala_id` to `Agendamento` model (optional foreign key).
  * Create CRUD endpoints for `Sala`.
  * Update appointment endpoints to include room information.

### T11.3 — Bloqueios de Agenda (Schedule Blocks)

* **Objective**: Allow blocking time slots for maintenance, holidays, etc.
* **Requirements**:
  * Create `BloqueioAgenda` model with fields: `medico_id`, `data_inicio`, `data_fim`, `motivo`.
  * Update `AgendamentoService` to check for schedule blocks.
  * Create CRUD endpoints for `BloqueioAgenda`.
  * Prevent appointments during blocked periods.

### T11.4 — Horários de Atendimento (Office Hours)

* **Objective**: Define working hours for each doctor.
* **Requirements**:
  * Create `HorarioAtendimento` model with fields: `medico_id`, `dia_semana`, `hora_inicio`, `hora_fim`.
  * Update `AgendamentoService` to validate appointments are within office hours.
  * Create CRUD endpoints for `HorarioAtendimento`.
  * Prevent appointments outside office hours.

---

## EPIC 12 — Deployment

### T12.1 — Docker and docker-compose setup

* **Objective**: Containerize the application for easy deployment.
* **Requirements**:
  * Create `Dockerfile` for the API.
  * Create `docker-compose.yml` with PostgreSQL and API services.
  * Add environment variable configuration for Docker.
  * Create `.dockerignore` file.
  * Document deployment process.

**Example `Dockerfile`:**

```dockerfile
FROM python:3.11-slim

# Install uv
COPY --from=ghcr.io/astral-sh/uv:latest /uv /usr/local/bin/uv

WORKDIR /app

# Copy dependency files
COPY pyproject.toml uv.lock ./

# Install dependencies
RUN uv sync --frozen

# Copy application code
COPY . .

# Expose port
EXPOSE 8000

# Run application
CMD ["uv", "run", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

**Example `docker-compose.yml`:**

```yaml
version: '3.8'

services:
  db:
    image: postgres:14
    environment:
      POSTGRES_USER: clinica
      POSTGRES_PASSWORD: clinica
      POSTGRES_DB: clinica_db
    volumes:
      - postgres_data:/var/lib/postgresql/data
    ports:
      - "5432:5432"

  api:
    build: .
    environment:
      DATABASE_URL: postgresql+psycopg://clinica:clinica@db:5432/clinica_db
    ports:
      - "8000:8000"
    depends_on:
      - db
    command: >
      sh -c "uv run alembic upgrade head &&
             uv run uvicorn app.main:app --host 0.0.0.0 --port 8000"

volumes:
  postgres_data:
```

### T12.2 — Production configuration

* **Objective**: Configure application for production deployment.
* **Requirements**:
  * Set up production environment variables.
  * Configure logging.
  * Set up health check endpoints for monitoring.
  * Document production deployment steps.

---

## Notes

* All code examples include detailed comments for learning purposes.
* Environment variables are used throughout to avoid hard-coding.
* Code quality tools (ruff, black, mypy) are enforced via pre-commit hooks.
* Project management uses `uv` instead of traditional pip/venv setup.
* All API routes and constants are loaded from environment variables.
