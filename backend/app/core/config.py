from functools import lru_cache
from typing import List

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = Field(default="AI-Based Intelligent Road & Vehicle Safety Monitoring System")
    app_version: str = Field(default="0.1.0")
    api_host: str = Field(default="127.0.0.1")
    api_port: int = Field(default=8000)
    database_url: str = Field(default="sqlite:///./road_safety.db")
    mock_mode: bool = Field(default=True)
    log_level: str = Field(default="INFO")
    cors_origins: str = Field(default="http://localhost:5173")
    alert_cooldown_seconds: int = Field(default=60)
    default_confidence_threshold: float = Field(default=0.5)
    vehicle_model_path: str = Field(default="")
    pothole_model_path: str = Field(default="")
    helmet_model_path: str = Field(default="")
    seatbelt_model_path: str = Field(default="")

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", case_sensitive=False)

    @property
    def cors_origins_list(self) -> List[str]:
        return [origin.strip() for origin in self.cors_origins.split(",") if origin.strip()]


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()
