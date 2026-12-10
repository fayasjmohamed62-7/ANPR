import logging

from pathlib import Path
from logging.handlers import RotatingFileHandler


def setup_logger():

    Path("logs").mkdir(exist_ok=True)

    logger = logging.getLogger("project_black")
    logger.setLevel(logging.INFO)
    logger.propagate = False

    if not logger.handlers:

        handler = RotatingFileHandler(
            "logs/backend.log",
            maxBytes=5 * 1024 * 1024,
            backupCount=3
        )

        formatter = logging.Formatter(
            "%(asctime)s | %(levelname)s | %(message)s"
        )

        handler.setFormatter(formatter)
        logger.addHandler(handler)

    return logger


logger = setup_logger()