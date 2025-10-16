"""
Configuration Management using Pydantic Settings
"""

from pydantic_settings import BaseSettings
from pydantic import Field
from pathlib import Path
from typing import Optional


class Settings(BaseSettings):
    """Application settings"""

    # App Info
    APP_NAME: str = "SpectraGenius Pro"
    APP_VERSION: str = "2.0.0"
    DEBUG: bool = True

    # Server Config
    HOST: str = "0.0.0.0"
    PORT: int = 8000

    # Directories
    DATABASE_DIR: str = "./databases"
    UPLOAD_DIR: str = "./app/static/uploads"
    RESULTS_DIR: str = "./results"

    # Processing Defaults
    DEFAULT_WAVENUMBER_MIN: int = 400
    DEFAULT_WAVENUMBER_MAX: int = 4000
    DEFAULT_RESOLUTION: int = 4

    # API Keys
    NIST_API_KEY: Optional[str] = None
    OPENSPECY_API_KEY: Optional[str] = None

    model_config = {
        "env_file": ".env",
        "env_file_encoding": "utf-8",
        "case_sensitive": True,
    }


# Create global settings instance
settings = Settings()
