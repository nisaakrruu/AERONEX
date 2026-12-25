
import os
from dataclasses import dataclass


VALID_LOG_LEVELS = {
    "DEBUG",
    "INFO",
    "WARNING",
    "ERROR",
    "CRITICAL"
}


@dataclass(frozen=True, slots=True)
class Settings:
    environment: str
    log_level: str

    @classmethod
    def from_environment(cls) -> "Settings":
        environment = os.getenv(
            "AERONEX_ENV",
            "development"
        ).strip().lower()

        log_level = os.getenv(
            "AERONEX_LOG_LEVEL",
            "INFO"
        ).strip().upper()

        if log_level not in VALID_LOG_LEVELS:
            raise ValueError(
                f"Invalid log level: {log_level}"
            )

        return cls(
            environment=environment,
            log_level=log_level
        )
