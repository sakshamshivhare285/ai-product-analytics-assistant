import importlib
import os

from app.core import config


def test_app_env_uses_environment_variable(monkeypatch):
    monkeypatch.setenv("APP_ENV", "testing")

    updated_config = importlib.reload(config)

    assert updated_config.APP_ENV == "testing"


def test_log_level_uses_environment_variable(monkeypatch):
    monkeypatch.setenv("LOG_LEVEL", "DEBUG")

    updated_config = importlib.reload(config)

    assert updated_config.LOG_LEVEL == "DEBUG"


def test_database_url_uses_environment_variable(monkeypatch):
    monkeypatch.setenv(
        "DATABASE_URL",
        "postgresql://test:test@localhost/test_db",
    )

    updated_config = importlib.reload(config)

    assert updated_config.DATABASE_URL == ("postgresql://test:test@localhost/test_db")


def test_config_uses_default_values(monkeypatch):
    monkeypatch.setenv("PYTHON_DOTENV_DISABLED", "1")

    monkeypatch.delenv("APP_ENV", raising=False)
    monkeypatch.delenv("LOG_LEVEL", raising=False)
    monkeypatch.delenv("DATABASE_URL", raising=False)

    updated_config = importlib.reload(config)

    assert updated_config.APP_ENV == "development"
    assert updated_config.LOG_LEVEL == "INFO"
    assert updated_config.DATABASE_URL == ""


def test_load_environment_reads_values_from_file(tmp_path, monkeypatch):
    env_file = tmp_path / ".env"

    env_file.write_text(
        "APP_ENV=from_test_file\nLOG_LEVEL=WARNING\n",
        encoding="utf-8",
    )

    monkeypatch.delenv("APP_ENV", raising=False)
    monkeypatch.delenv("LOG_LEVEL", raising=False)
    monkeypatch.delenv("PYTHON_DOTENV_DISABLED", raising=False)

    config.load_environment(env_file)

    assert os.getenv("APP_ENV") == "from_test_file"
    assert os.getenv("LOG_LEVEL") == "WARNING"


def test_environment_variable_overrides_env_file(tmp_path, monkeypatch):
    env_file = tmp_path / ".env"

    env_file.write_text(
        "APP_ENV=development\n",
        encoding="utf-8",
    )

    monkeypatch.setenv("APP_ENV", "production")

    config.load_environment(env_file)

    assert os.getenv("APP_ENV") == "production"
