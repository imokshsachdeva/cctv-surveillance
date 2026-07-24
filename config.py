# d:/AI CCTV SECURITY/ai_cctv_system/config.py
"""
Centralized configuration for the AI CCTV Surveillance System.
Modify these values to adapt the system to your environment.
"""

import pathlib
from dataclasses import dataclass, field
from typing import List

BASE_DIR = pathlib.Path(__file__).parent.resolve()


@dataclass
class Config:
    # ----------------------------------------------------------------------
    # Video source configuration
    # ----------------------------------------------------------------------
    # Camera index (int) for local webcam, or file path / RTSP URL (str)
    VIDEO_SOURCE: int | str = 0  # default: first webcam
    # Desired frame dimensions (width, height). Set to None for original size.
    FRAME_WIDTH: int | None = 1280
    FRAME_HEIGHT: int | None = 720

    # ----------------------------------------------------------------------
    # YOLO model configuration
    # ----------------------------------------------------------------------
    # Path to the YOLOv8 model file (.pt). Uses ultralytics default if None.
    YOLO_MODEL_PATH: str | None = None
    # Confidence threshold for detection filtering
    CONFIDENCE_THRESHOLD: float = 0.35
    # Names of classes considered threats. Must match model class names.
    THREAT_CLASSES: List[str] = field(
        default_factory=lambda: [
            "fire",
            "smoke",
            "knife",
            "gun",
            "person",
            "violence",
        ]
    )

    # ----------------------------------------------------------------------
    # Event Analyzer thresholds
    # ----------------------------------------------------------------------
    # Ratio of width/height > this indicates a possible fall (lying down)
    FALL_RATIO_THRESHOLD: float = 1.8

    # ----------------------------------------------------------------------
    # Alert system configuration
    # ----------------------------------------------------------------------
    ALERT_LOG_PATH: pathlib.Path = BASE_DIR / "alerts.log"
    BEEP_FREQUENCY: int = 1000  # Hz
    BEEP_DURATION_MS: int = 200

    # ----------------------------------------------------------------------
    # Misc
    # ----------------------------------------------------------------------
    FPS_BUFFER_SIZE: int = 30


# Export a singleton for easy import
cfg = Config()
