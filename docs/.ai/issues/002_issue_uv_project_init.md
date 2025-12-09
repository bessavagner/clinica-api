# Initialize project with uv and configure Python environment

## Description

Set up the Python project using `uv` package manager, creating a reproducible development environment with all required dependencies for FastAPI, SQLModel, PostgreSQL, Alembic, and Pytest.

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

- [x] Critical (blocks development/production)
- [ ] High (should be addressed soon)
- [ ] Medium (plan to address)
- [ ] Low (nice to have)

## Current Behavior

No Python project structure exists. Dependencies and virtual environment need to be configured.

## Expected Behavior

A fully initialized Python project with:
- `pyproject.toml` with project metadata
- `uv.lock` lockfile for reproducible builds
- Virtual environment managed by `uv`
- All required dependencies installed:
  - FastAPI and Uvicorn
  - SQLModel and PostgreSQL driver (psycopg)
  - Alembic for migrations
  - Pytest and HTTPX for testing
  - Development tools (ruff, black, mypy, pre-commit)

## Prerequisites

- `uv` package manager installed (see [uv installation guide](https://docs.astral.sh/uv/getting-started/installation/))
- Python 3.11+ available on system

## Implementation Steps

### Step 1: Initialize project with uv

```bash
# Initialize a new Python project with uv
uv init clinica-api
cd clinica-api

# This creates a pyproject.toml file with project metadata
```

### Step 2: Add dependencies using uv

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

### Step 3: Create virtual environment and install dependencies

```bash
# uv automatically manages the virtual environment
# Sync dependencies (creates .venv if needed and installs all packages)
uv sync

# Activate the virtual environment (if needed for manual commands)
source .venv/bin/activate  # Linux/Mac
# .venv\Scripts\activate  # Windows
```

**Note**: `uv` handles virtual environment creation and dependency management automatically. The `uv sync` command ensures all dependencies from `uv.lock` are installed.

## Acceptance Criteria

- [ ] Project initialized with `uv init`
- [ ] `pyproject.toml` created with project metadata
- [ ] All main dependencies added:
  - [ ] `fastapi` and `uvicorn[standard]`
  - [ ] `sqlmodel` and `psycopg[binary]`
  - [ ] `alembic`
  - [ ] `pytest` and `httpx`
- [ ] All development dependencies added:
  - [ ] `python-dotenv` (dev)
  - [ ] `ruff`, `black`, `mypy` (dev)
  - [ ] `pre-commit` (dev)
- [ ] `uv.lock` file generated
- [ ] Virtual environment created and dependencies installed via `uv sync`
- [ ] Dependencies can be verified with `uv pip list`

## Related Issues

- Depends on #001 (Create repository and project conventions)
- Blocks #003 (Configure environment variables)
- Part of EPIC 1: Repository Bootstrap and Basic Infrastructure

## Labels

`task`, `epic-1`, `infrastructure`, `priority: critical`, `dependencies`

## References

- [uv Documentation](https://docs.astral.sh/uv/)
- [uv Getting Started Guide](https://docs.astral.sh/uv/getting-started/installation/)
- [FastAPI Installation](https://fastapi.tiangolo.com/tutorial/)
- [SQLModel Installation](https://sqlmodel.tiangolo.com/tutorial/)

