
from .config import Settings
from .logging_config import configure_logging
from .system_info import (
    collect_system_info,
    format_system_report
)


def main() -> int:
    settings = Settings.from_environment()

    logger = configure_logging(
        settings.log_level
    )
    logger.debug("Debug logging is enabled.")
    logger.info("Starting AERONEX.")
    logger.info(
        "Environment: %s",
        settings.environment
    )

    system_info = collect_system_info()

    print(format_system_report(system_info))

    logger.info("AERONEX initialized successfully.")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
