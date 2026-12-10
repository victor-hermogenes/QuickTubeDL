"""
Video model layer following MVC architecture principles.
Based on: https://www.kaashivinfotech.com/blog/mvc-architecture-aspnet-java/
"""

from dataclasses import dataclass
from typing import Optional
from pydantic import BaseModel


@dataclass
class VideoInfo:
    """
    Video information model.
    Follows: https://www.kaashivinfotech.com/blog/mvc-architecture-aspnet-java/
    """
    url: str
    title: str
    thumbnail_url: Optional[str] = None
    duration: Optional[str] = None
    view_count: Optional[int] = None


@dataclass
class DownloadInfo:
    """
    Download tracking model.
    """
    video_url: str
    destination_folder: str
    format: str  # mp4, mp3
    status: str  # pending, processing, completed, failed
    progress: int = 0
    error_message: Optional[str] = None


@dataclass
class VideoDownloadRequest:
    """
    Video download request model.
    """
    video_url: str
    destination_folder: str
    format: str = "mp4"


@dataclass
class VideoPreview:
    """
    Video preview information.
    """
    preview_path: str
    video_url: str
    title: str


class VideoModel:
    """
    Base video model class.
    """
    pass


# Model factory
def create_video_info(url: str) -> VideoInfo:
    """
    Create video info object from URL.
    """
    return VideoInfo(
        url=url,
        title="TBD",
        thumbnail_url=None,
        duration=None,
        view_count=None
    )


# Endpoints
ENDPOINTS = {
    "get_video_info": "/api/video/info",
    "download_video": "/api/video/download",
    "get_download_status": "/api/download/status",
    "preview_video": "/api/video/preview"
}
