"""
Controller layer following MVC architecture.
Based on: https://www.kaashivinfotech.com/blog/mvc-architecture-aspnet-java/
"""

from typing import Dict
from dataclasses import dataclass

from models.video_model import VideoInfo, VideoDownloadRequest, VideoPreview
from services.yt_service import YoutubeService
from services.download_service import DownloadService
from utils.logger import logger


# Initialize services
yt_service = YoutubeService()
download_service = DownloadService()


@dataclass
class DownloadRequest:
    """
    Download request handler.
    """
    url: str
    folder: str
    format: str = "mp4"


class VideoController:
    """
    Main application controller.
    """

    def __init__(self):
        self.yt_service = YoutubeService()
        self.download_service = DownloadService()

    def initialize(self) -> None:
        """Initialize the controller."""
        self.yt_service.initialize()
        self.download_service.initialize()

    def get_video_info(self, url: str) -> VideoInfo:
        """
        Get video information.
        """
        return self.yt_service.get_video_info(url)

    def get_highest_resolution(self, url: str) -> str:
        """
        Get highest resolution stream.
        """
        return self.yt_service.get_highest_resolution(url)

    def download_video(self, request: DownloadRequest) -> str:
        """
        Download video.
        """
        request_dict = {
            "url": request.url,
            "folder": request.folder,
            "format": request.format
        }

        return self.download_service.download_video(request_dict)

    def preview_video(self, url: str) -> VideoPreview:
        """
        Preview video.
        """
        video_info = self.yt_service.get_video_info(url)
        preview_path = "/tmp/preview.mp4"

        return VideoPreview(
            preview_path=preview_path,
            video_url=video_info.url,
            title=video_info.title
        )


# Initialize controller
controller = VideoController()
