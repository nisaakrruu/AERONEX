
from .config import Settings
from .logging_config import configure_logging
from .system_info import (
    collect_system_info,
    format_system_report
)
from ._aeronex_cpp import CoreEngine


def main() -> int:
    settings = Settings.from_environment()

    logger = configure_logging(settings.log_level)

    logger.debug("Debug logging is enabled.")
    logger.info("Starting AERONEX.")
    logger.info("Environment: %s", settings.environment)

    # Initialize the C++ core
    engine = CoreEngine()

    logger.info(
        "C++ Core: %s",
        engine.initialize()
    )

    logger.info(
        "Core Version: %s",
        engine.version
    )

    # Collect Python system information
    system_info = collect_system_info()

    print(format_system_report(system_info))

    logger.info("AERONEX initialized successfully.")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
