# d:/AI CCTV SECURITY/ai_cctv_system/modules/video_capture.py
"""
VideoCapture module – wraps OpenCV's VideoCapture with safe handling,
resizing, and status checks.
"""

import cv2
from typing import Tuple, Optional
from config import cfg


class VideoCaptureError(RuntimeError):
    """Raised when the video source cannot be opened or read."""


class VideoCapture:
    """
    Handles video acquisition from a webcam, video file, or network stream.
    """

    def __init__(self, source: int | str = cfg.VIDEO_SOURCE):
        """Initialise the OpenCV capture object.

        Parameters
        ----------
        source : int | str
            Index of webcam (int) or path / URL of video source.
        """
        self.source = source
        self.cap = cv2.VideoCapture(self.source)
        if not self.cap.isOpened():
            raise VideoCaptureError(f"Unable to open video source: {self.source}")
        # Apply optional resizing settings from config
        if cfg.FRAME_WIDTH is not None:
            self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, cfg.FRAME_WIDTH)
        if cfg.FRAME_HEIGHT is not None:
            self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, cfg.FRAME_HEIGHT)

    def read(self) -> Tuple[bool, Optional[cv2.Mat]]:
        """Grab a single frame.

        Returns
        -------
        success : bool
            Whether a frame was successfully captured.
        frame : cv2.Mat | None
            The captured frame (BGR) or None on failure.
        """
        success, frame = self.cap.read()
        if not success:
            raise VideoCaptureError("Failed to read a frame from the video source.")
        return success, frame

    def release(self) -> None:
        """Release the underlying VideoCapture resources safely."""
        if self.cap.isOpened():
            self.cap.release()
