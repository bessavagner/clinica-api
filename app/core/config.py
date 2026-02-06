"""
Application configuration using Pydantic Settings and environment variables.
All configuration values are loaded from environment variables via python-dotenv.
"""

from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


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


@lru_cache
def get_settings() -> Settings:
    """
    Cached settings instance.
    Using lru_cache ensures Settings is only loaded once.
    """
    return Settings()


# Global settings instance
settings = get_settings()
