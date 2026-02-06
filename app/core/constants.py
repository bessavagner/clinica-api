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
