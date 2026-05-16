import os
from dataclasses import dataclass, field

def _get_env_list(key: str, default: str) -> list[str]:
    val = os.getenv(key, default)
    return val.split(",") if val else []

@dataclass
class Settings:
    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite+aiosqlite:///data/toolhub.db")
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")
    CORS_ORIGINS: list[str] = field(default_factory=lambda: os.getenv("CORS_ORIGINS", "http://localhost").split(","))
    APP_NAME: str = "ToolHub"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = os.getenv("DEBUG", "false").lower() == "true"

settings = Settings()
