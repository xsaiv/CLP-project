import logging

from logging.handlers import (
    RotatingFileHandler
)

from pathlib import Path


LOG_DIRECTORY = Path("logs")

LOG_DIRECTORY.mkdir(
    exist_ok=True
)

LOG_FILE = (
    LOG_DIRECTORY /
    "phishguard.log"
)


logger = logging.getLogger(
    "phishguard"
)

logger.setLevel(
    logging.INFO
)


formatter = logging.Formatter(
    "%(asctime)s | "
    "%(levelname)s | "
    "%(message)s"
)


if not logger.handlers:

    console_handler = (
        logging.StreamHandler()
    )

    console_handler.setFormatter(
        formatter
    )


    file_handler = RotatingFileHandler(
        LOG_FILE,
        maxBytes=1_000_000,
        backupCount=3,
        encoding="utf-8"
    )

    file_handler.setFormatter(
        formatter
    )


    logger.addHandler(
        console_handler
    )

    logger.addHandler(
        file_handler
    )


logger.propagate = False
