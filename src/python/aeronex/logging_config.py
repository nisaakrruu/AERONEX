
import logging


def configure_logging(level: str = "INFO") -> logging.Logger:
    normalized_level = level.upper()

    numeric_level = getattr(
        logging,
        normalized_level,
        None
    )

    if not isinstance(numeric_level, int):
        raise ValueError(
            f"Invalid logging level: {level}"
        )

    logger = logging.getLogger("aeronex")

    logger.setLevel(numeric_level)
    logger.propagate = False

    if not logger.handlers:
        handler = logging.StreamHandler()

        formatter = logging.Formatter(
            fmt=(
                "%(asctime)s | "
                "%(levelname)-8s | "
                "%(name)s | "
                "%(message)s"
            ),
            datefmt="%Y-%m-%d %H:%M:%S"
        )

        handler.setFormatter(formatter)
        logger.addHandler(handler)

    for handler in logger.handlers:
        handler.setLevel(numeric_level)

    return logger
