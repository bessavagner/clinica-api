# Configure SQLModel engine and session for PostgreSQL

## Description

Set up SQLModel database engine and session management for PostgreSQL, implementing the "one session per request" pattern for FastAPI.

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

No database connection configured. Need to set up SQLModel engine and session management.

## Expected Behavior

Database connection infrastructure in place with:
- `app/db/engine.py`: Database engine creation using connection string from environment variables
- `app/db/session.py`: Session dependency function for FastAPI
- Connection pooling configured appropriately
- Session lifecycle managed automatically by FastAPI

## Implementation Steps

### Step 1: Create `app/db/engine.py`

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

### Step 2: Create `app/db/session.py`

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

## Acceptance Criteria

- [ ] `app/db/engine.py` created with engine configuration
- [ ] Engine uses `settings.database_url` from environment variables
- [ ] Engine configured with:
  - [ ] `echo=settings.debug` for SQL query logging
  - [ ] `pool_pre_ping=True` for connection verification
  - [ ] `pool_size=5` for connection pooling
  - [ ] `max_overflow=10` for additional connections
- [ ] `app/db/session.py` created with session management
- [ ] `get_session()` context manager implemented
- [ ] `get_db()` FastAPI dependency function implemented
- [ ] Session dependency can be used in route handlers
- [ ] Database connection can be tested (connection to PostgreSQL works)

## Related Issues

- Depends on #006 (Basic FastAPI application configuration)
- Blocks #008 (Define base model)
- Blocks #009 (Model Especialidade)
- Part of EPIC 2: FastAPI Application Configuration + SQLModel + PostgreSQL

## Labels

`task`, `epic-2`, `database`, `sqlmodel`, `priority: critical`

## References

- [SQLModel Tutorial](https://sqlmodel.tiangolo.com/tutorial/)
- [FastAPI SQL Databases](https://fastapi.tiangolo.com/tutorial/sql-databases/)
- [SQLModel Engine](https://sqlmodel.tiangolo.com/tutorial/connect/)
- [SQLAlchemy Engine Configuration](https://docs.sqlalchemy.org/en/20/core/engines.html)

