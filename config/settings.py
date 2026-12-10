"""
Configuration settings for QuickTubeDL application.
Based on Python Good Practices: https://realpython.com/tutorials/best-practices/
"""

from pydantic import SettingsConfig
from typing import Final


class AppSettings:
    """Application-wide configuration constants."""

    # Theme colors (YouTube Dark Mode)
    BG_COLOR: Final[str] = "#181818"
    FG_COLOR: Final[str] = "#FFFFFF"
    BUTTON_BG_COLOR: Final[str] = "#282828"
    BUTTON_FG_COLOR: Final[str] = "#FFFFFF"

    # Default paths
    DEFAULT_DOWNLOAD_FOLDER: Final[str] = "/home/victor/Desktop/Downloads"
    TEMP_DIRECTORY: Final[str] = "/tmp"

    # Maximum allowed URL length
    MAX_URL_LENGTH: Final[int] = 500

    # Allowed file extensions
    ALLOWED_EXTENSIONS: Final[list[str]] = ["mp4", "mp3", "webm", "wav"]


def validate_url(url: str) -> bool:
    """
    Validate YouTube URL format.
    Server-side validation per OWASP guidelines.
    """
    MAX_URL_LENGTH = 500
    if len(url) > MAX_URL_LENGTH:
        return False
    return "youtube.com" in url or "music.youtube.com" in url


# Settings configuration
settings_config = SettingsConfig(
    arbitrary_types_allowed=False,
    frozen=True,
    extra="forbid",
)
