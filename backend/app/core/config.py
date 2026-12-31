from pydantic import model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "CareerPath AI"
    environment: str = "development"
    # Development fallback only. Production startup rejects this value.
    secret_key: str = "development-only-change-me"
    access_token_expire_minutes: int = 60
    database_url: str = "sqlite:///./careerpath.db"
    cors_origins: str = "http://localhost:5173"
    max_resume_bytes: int = 5 * 1024 * 1024
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    @model_validator(mode="after")
    def validate_production_security(self):
        if self.environment.strip().lower() in {"production", "prod"}:
            secret = self.secret_key
            if secret == "development-only-change-me" or len(secret.encode("utf-8")) < 32:
                raise ValueError("Production requires SECRET_KEY to be a unique random value of at least 32 bytes.")
            if self.access_token_expire_minutes < 5 or self.access_token_expire_minutes > 120:
                raise ValueError("Production access-token lifetime must be between 5 and 120 minutes.")
            origins = [origin.strip() for origin in self.cors_origins.split(",") if origin.strip()]
            if not origins or any(not origin.startswith("https://") or origin == "*" for origin in origins):
                raise ValueError("Production CORS_ORIGINS must contain only explicit HTTPS origins.")
            if not self.database_url.startswith(("postgresql://", "postgresql+psycopg://")):
                raise ValueError("Production requires PostgreSQL. SQLite is not supported in production.")
        return self


# Shared validated settings instance imported by the application modules.
settings = Settings()
