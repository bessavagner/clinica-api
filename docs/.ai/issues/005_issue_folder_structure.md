# Define initial folder structure

## Description

Establish a layered folder structure for the Clinic Appointment Management API, organizing code by responsibility (API, domain, persistence, tests) to promote maintainability and scalability.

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

No folder structure exists. Project needs organized directory layout.

## Expected Behavior

A well-organized folder structure following FastAPI best practices:

```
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

## Implementation Steps

### Step 1: Create main directories

```bash
# Create main directories
mkdir -p app/{api/v1,core,db,models,schemas,services}
mkdir -p tests/{api,services,db}
mkdir -p scripts
mkdir -p alembic/versions
```

### Step 2: Create `__init__.py` files

```bash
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

## Folder Structure Rationale

- **`app/api/v1/`**: API route handlers organized by version
- **`app/core/`**: Core configuration and constants
- **`app/db/`**: Database engine and session management
- **`app/models/`**: SQLModel database models
- **`app/schemas/`**: Pydantic schemas for API requests/responses
- **`app/services/`**: Business logic layer
- **`tests/`**: Test files mirroring app structure
- **`alembic/`**: Database migration files
- **`scripts/`**: Utility scripts

## Acceptance Criteria

- [ ] All main directories created:
  - [ ] `app/api/v1/`
  - [ ] `app/core/`
  - [ ] `app/db/`
  - [ ] `app/models/`
  - [ ] `app/schemas/`
  - [ ] `app/services/`
  - [ ] `tests/api/`
  - [ ] `tests/services/`
  - [ ] `tests/db/`
  - [ ] `scripts/`
  - [ ] `alembic/versions/`
- [ ] All `__init__.py` files created to make directories Python packages
- [ ] Folder structure follows FastAPI best practices
- [ ] Structure supports layered architecture (API / domain / persistence)
- [ ] Test structure mirrors application structure

## Related Issues

- Depends on #003 (Configure environment variables)
- Depends on #004 (Configure code quality tools)
- Blocks #006 (Basic FastAPI application configuration)
- Part of EPIC 1: Repository Bootstrap and Basic Infrastructure

## Labels

`task`, `epic-1`, `infrastructure`, `priority: high`, `architecture`

## References

- [FastAPI Project Structure](https://fastapi.tiangolo.com/tutorial/bigger-applications/)
- [SQLModel Project Structure](https://sqlmodel.tiangolo.com/tutorial/)
- [Python Package Structure](https://docs.python.org/3/tutorial/modules.html#packages)

