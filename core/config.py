from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Optional

class Settings(BaseSettings):
    """
    Application core settings handled by Pydantic.
    Pydantic will automatically read these from environment variables or a .env file.
    """
    PROJECT_NAME: str = "CV Matching AI System"
    API_V1_STR: str = "/api/v1"
    
    # AI / LLM Configuration
    OLLAMA_BASE_URL: str = "http://localhost:11434"
    LLM_MODEL: str = "llama3"
    
    # Connection Timeouts (LLMs can be slow, so we set a higher timeout)
    LLM_TIMEOUT_SECONDS: int = 60
    
    # Queue / Cache Settings
    # We provide a default, but in production this comes from the .env file
    REDIS_URL: str = "redis://localhost:6379/0"
    
    # Database Settings (For later, when we store match history)
    DATABASE_URL: Optional[str] = "sqlite+aiosqlite:///./cv_matcher.db"

    # Pydantic v2 Configuration
    model_config = SettingsConfigDict(env_file=".env", case_sensitive=True, extra="ignore")

# Instantiate settings to be imported across the app
settings = Settings()
