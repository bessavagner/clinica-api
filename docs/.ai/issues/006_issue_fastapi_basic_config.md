# Basic FastAPI application configuration

## Description

Set up the core FastAPI application instance with health check endpoint, router inclusion, and configuration management using environment variables.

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

No FastAPI application exists. Need to create the main application instance.

## Expected Behavior

A working FastAPI application with:
- `app/core/config.py`: Settings class using Pydantic Settings
- `app/core/constants.py`: Constants loaded from environment variables
- `app/main.py`: FastAPI app instance with health check endpoint
- All configuration loaded from environment variables
- Router structure ready for API endpoints

## Implementation Steps

### Step 1: Create `app/core/config.py`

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

### Step 2: Create `app/core/constants.py`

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

### Step 3: Create `app/main.py`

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

### Step 4: Install pydantic-settings

```bash
uv add pydantic-settings
```

## Acceptance Criteria

- [ ] `app/core/config.py` created with `Settings` class
- [ ] Settings class loads from `.env` file
- [ ] Settings class includes all required configuration fields
- [ ] `get_settings()` function implemented with caching
- [ ] `app/core/constants.py` created with constants from settings
- [ ] `app/main.py` created with FastAPI app instance
- [ ] Health check endpoint implemented at `/health`
- [ ] Router structure prepared (routers can be stubs initially)
- [ ] Application can be started with `uvicorn app.main:app --reload`
- [ ] Health check endpoint returns `{"status": "ok"}` at `/health`
- [ ] OpenAPI docs accessible at `/docs`

## Related Issues

- Depends on #005 (Define initial folder structure)
- Blocks #007 (Configure SQLModel engine and session)
- Blocks #008 (Define base model)
- Part of EPIC 2: FastAPI Application Configuration + SQLModel + PostgreSQL

## Labels

`task`, `epic-2`, `fastapi`, `priority: critical`, `configuration`

## References

- [FastAPI Tutorial](https://fastapi.tiangolo.com/tutorial/)
- [FastAPI Settings](https://fastapi.tiangolo.com/advanced/settings/)
- [Pydantic Settings](https://docs.pydantic.dev/latest/concepts/pydantic_settings/)
- [FastAPI Project Structure](https://fastapi.tiangolo.com/tutorial/bigger-applications/)

