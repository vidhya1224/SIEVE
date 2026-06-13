"""Application configuration loaded from environment / .env."""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Read .env and environment variables. See ../.env.example for defaults."""

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    # LLM
    groq_api_key: str = ""
    groq_model: str = "llama-3.1-70b-versatile"
    ollama_base_url: str = "http://localhost:11434"
    ollama_model: str = "qwen2.5:7b"

    # Stores
    qdrant_url: str = "http://localhost:6333"
    qdrant_collection: str = "candidates"
    sqlite_path: str = "./data/sieve.db"

    # API
    cors_origins: str = "http://localhost:5173"

    # Logging
    log_level: str = "INFO"


settings = Settings()
