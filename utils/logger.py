"""
Logger utility following Python Good Practices.
Based on: https://www.scrums.com/blog/code-refactoring-reviving-software
"""

import logging
from typing import Optional


class ApplicationLogger:
    """
    Application logger with proper configuration.
    Follows: https://core.cz/en/services/qa-testing-observability/
    """

    def __init__(self, name: str = "QuickTubeDL"):
        self.name = name
        self._setup_logger()

    def _setup_logger(self) -> None:
        """Configure logger with proper logging levels."""
        self.logger = logging.getLogger(self.name)
        self.logger.setLevel(logging.INFO)

        # Create handler
        formatter = logging.Formatter(
            "%(asctime)s - %(levelname)s - %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S"
        )
        handler = logging.StreamHandler()
        handler.setFormatter(formatter)
        self.logger.addHandler(handler)

        # Set up file handler for error logs
        error_handler = logging.FileHandler("errors.log")
        error_handler.setLevel(logging.ERROR)
        error_handler.setFormatter(formatter)
        self.logger.addHandler(error_handler)

    def info(self, message: str, **kwargs) -> None:
        self.logger.info(message, **kwargs)

    def warning(self, message: str, **kwargs) -> None:
        self.logger.warning(message, **kwargs)

    def error(self, message: str, **kwargs) -> None:
        self.logger.error(message, **kwargs)

    def debug(self, message: str, **kwargs) -> None:
        self.logger.debug(message, **kwargs)


# Initialize application logger
logger = ApplicationLogger("QuickTubeDL")
