"""
Download service layer following MVC architecture.
Based on: https://www.kaashivinfotech.com/blog/mvc-architecture-aspnet-java/
"""

import os
import tempfile
from typing import Optional
from threading import Thread

from models.video_model import DownloadInfo
from utils.logger import logger
from services.yt_service import YoutubeService
from pytube import YouTube
from pytube.exceptions import InvalidURL, PytubeError


class DownloadService:
    """
    Service for handling video/music downloads.
    """

    def __init__(self):
        self.yt_service = YoutubeService()

    def initialize(self) -> None:
        """Initialize download service."""
        self.yt_service.initialize()

    def download_video(self, request: dict) -> str:
        """
        Download video from YouTube.
        """
        url = request["url"]
        folder = request["folder"]
        format_type = request.get("format", "mp4")

        # Validate format
        if format_type not in ["mp4", "mp3"]:
            raise ValueError(f"Invalid format: {format_type}")

        try:
            # Initialize YouTube service
            self.yt_service.initialize()

            # Get video info
            video_info = self.yt_service.get_video_info(url)
            logger.info(f"Video found: {video_info.title}")

            # Get highest resolution
            stream_info = self.yt_service.get_highest_resolution(url)

            # Download in a separate thread
            thread = Thread(target=self._download_thread, args=(url, folder, format_type, stream_info))
            thread.start()
            return "download_started"

        except ValueError as e:
            raise ValueError(f"Download error: {e}")
        except Exception as e:
            raise RuntimeError(f"Download failed: {e}")

    def _download_thread(self, url: str, folder: str, format_type: str, stream_info: str) -> None:
        """
        Download thread to keep GUI responsive.
        """
        try:
            import pytube

            yt = YouTube(url)
            stream = yt.streams.get_highest_resolution()
            stream.download(output_path=folder)

            logger.info(f"Download completed: {stream_info}")
            self._update_status(url, folder, format_type, stream_info, "completed")

        except Exception as e:
            logger.error(f"Download failed: {e}")
            self._update_status(url, folder, format_type, None, "failed")

    def _update_status(self, url: str, folder: str, format_type: str, stream_info: str, status: str) -> None:
        """
        Update download status.
        """
        pass


# Initialize download service
download_service = DownloadService()
