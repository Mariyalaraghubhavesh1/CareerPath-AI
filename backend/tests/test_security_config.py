import pytest
from pydantic import ValidationError

from app.core.config import Settings


def test_production_rejects_development_jwt_secret():
    with pytest.raises(ValidationError):
        Settings(_env_file=None, environment="production", secret_key="development-only-change-me", database_url="postgresql://user:pass@localhost/db", cors_origins="https://careerpath-ai-frontend-qc26.onrender.com")


def test_production_rejects_short_jwt_secret():
    with pytest.raises(ValidationError):
        Settings(_env_file=None, environment="production", secret_key="too-short", database_url="postgresql://user:pass@localhost/db", cors_origins="https://careerpath-ai-frontend-qc26.onrender.com")


def test_production_rejects_wildcard_cors():
    with pytest.raises(ValidationError):
        Settings(_env_file=None, environment="production", secret_key="a" * 48, database_url="postgresql://user:pass@localhost/db", cors_origins="*")


def test_production_rejects_sqlite():
    with pytest.raises(ValidationError):
        Settings(_env_file=None, environment="production", secret_key="a" * 48, database_url="sqlite:///./test.db", cors_origins="https://careerpath-ai-frontend-qc26.onrender.com")


def test_production_accepts_long_secret_and_explicit_https_origin():
    settings = Settings(_env_file=None, environment="production", secret_key="a" * 48, database_url="postgresql://user:pass@localhost/db", cors_origins="https://careerpath-ai-frontend-qc26.onrender.com")
    assert settings.environment == "production"
