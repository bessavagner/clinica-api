# Basic Pytest configuration

## Description

Set up Pytest for automated testing, including configuration file, test database fixtures, and test client setup for FastAPI integration testing.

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

No testing infrastructure exists. Tests cannot be written or executed.

## Expected Behavior

Complete Pytest setup with:
- `pytest.ini` configuration file
- `tests/conftest.py` with database session fixtures
- Test client fixture for FastAPI
- SQLite in-memory database for testing
- Coverage configuration (optional)

## Implementation Steps

### Step 1: Create `pytest.ini`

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

### Step 2: Add pytest-cov for coverage

```bash
uv add --dev pytest-cov
```

### Step 3: Create `tests/conftest.py`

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

## Acceptance Criteria

- [ ] `pytest.ini` created with configuration
- [ ] `pytest-cov` added as dev dependency
- [ ] `tests/conftest.py` created
- [ ] `engine_test` fixture:
  - [ ] Uses SQLite in-memory database
  - [ ] Creates all tables
  - [ ] Has session scope
- [ ] `session` fixture:
  - [ ] Uses test engine
  - [ ] Rolls back after each test
  - [ ] Has function scope
- [ ] `client` fixture:
  - [ ] Overrides `get_db` dependency
  - [ ] Returns TestClient instance
  - [ ] Cleans up after test
- [ ] Tests can be run with `uv run pytest`
- [ ] Test fixtures work correctly

## Related Issues

- Depends on #006 (Basic FastAPI application configuration)
- Blocks #021 (Health check test)
- Blocks #022 (Patient creation and reading tests)
- Blocks #023 (Appointment conflict rule test)
- Part of EPIC 7: Automated Testing with Pytest

## Labels

`task`, `epic-7`, `testing`, `pytest`, `priority: high`

## References

- [Pytest Documentation](https://docs.pytest.org/)
- [FastAPI Testing](https://fastapi.tiangolo.com/tutorial/testing/)
- [Pytest Fixtures](https://docs.pytest.org/en/stable/fixture.html)

