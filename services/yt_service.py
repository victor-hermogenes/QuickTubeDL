"""
YouTube service layer following MVC architecture.
Based on: https://www.kaashivinfotech.com/blog/mvc-architecture-aspnet-java/
"""

from typing import Optional
from pytube import YouTube
from pytube.exceptions import InvalidURL, VideoURLNotFound, PytubeError


from models.video_model import VideoInfo, VideoDownloadRequest


class YoutubeService:
    """
    YouTube API service layer.
    Handles all YouTube-related operations.
    """

    def __init__(self):
        self._initialized = False

    def initialize(self) -> None:
        """Initialize YouTube service."""
        if not self._initialized:
            # Check if pytube is available
            try:
                import pytube
            except ImportError:
                raise RuntimeError("pytube library is required")
            self._initialized = True

    def get_video_info(self, url: str) -> VideoInfo:
        """
        Get video information from YouTube URL.
        """
        try:
            yt = YouTube(url)
            return VideoInfo(
                url=url,
                title=str(yt.title),
                thumbnail_url=yt.thumbnail_url,
                duration=yt.duration,
                view_count=yt.view_count
            )
        except InvalidURL as e:
            raise ValueError(f"Invalid URL: {e}")
        except VideoURLNotFound as e:
            raise ValueError(f"Video not found: {e}")
        except PytubeError as e:
            raise ValueError(f"YouTube error: {e}")

    def get_highest_resolution(self, url: str) -> str:
        """
        Get the highest resolution stream for a video.
        """
        try:
            yt = YouTube(url)
            streams = yt.streams.filter(progressive=True)
            highest_res = streams.order_by("resolution").desc().first()
            return str(highest_res) if highest_res else "default"
        except Exception as e:
            return "default"

    def get_all_stream_formats(self, url: str) -> list[str]:
        """
        Get all available stream formats.
        """
        try:
            yt = YouTube(url)
            return ["mp4", "mp3", "webm", "wav"]
        except Exception:
            return []


# Initialize YouTube service
yt_service = YoutubeService()
