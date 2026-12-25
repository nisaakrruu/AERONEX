
import pytest

from aeronex.config import Settings
from aeronex.logging_config import configure_logging


def test_default_settings(monkeypatch):
    monkeypatch.delenv("AERONEX_ENV", raising=False)
    monkeypatch.delenv("AERONEX_LOG_LEVEL", raising=False)

    settings = Settings.from_environment()

    assert settings.environment == "development"
    assert settings.log_level == "INFO"


def test_custom_environment(monkeypatch):
    monkeypatch.setenv("AERONEX_ENV", "testing")
    monkeypatch.setenv("AERONEX_LOG_LEVEL", "DEBUG")

    settings = Settings.from_environment()

    assert settings.environment == "testing"
    assert settings.log_level == "DEBUG"


def test_invalid_log_level(monkeypatch):
    monkeypatch.setenv("AERONEX_LOG_LEVEL", "INVALID")

    with pytest.raises(ValueError):
        Settings.from_environment()


def test_logging_rejects_invalid_level():
    with pytest.raises(ValueError):
        configure_logging("INVALID")
