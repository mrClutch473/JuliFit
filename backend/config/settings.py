from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field

class Settings(BaseSettings):
    PROJECT_TITLE: str
    POSTGRES_DB: str
    POSTGRES_USER: str
    POSTGRES_PASSWORD: str
    DATABASE_URL: str
    DATABASE_URL_LOCAL: str
    DEBUG:bool
    SECRET_KEY: str
    ALGORITHM: str
    OPENROUTER_API_KEY: str
    MAX_RETRY: int

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8"
    )

settings = Settings()