"""
Main FastAPI application entry point.
Configures the FastAPI app instance, includes routers, and sets up middleware.
"""

from fastapi import FastAPI

from app.api.v1 import agendamentos, especialidades, medicos, pacientes
from app.core.config import settings
from app.core.constants import (
    API_V1_PREFIX,
    HEALTH_CHECK_PATH,
    TAG_AGENDAMENTOS,
    TAG_ESPECIALIDADES,
    TAG_HEALTH,
    TAG_MEDICOS,
    TAG_PACIENTES,
)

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
