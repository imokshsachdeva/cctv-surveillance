# d:/AI CCTV SECURITY/ai_cctv_system/modules/data_preprocessing.py
"""
DataPreprocessing module – utilities to prepare frames for YOLO inference.
"""

import cv2
import numpy as np


class DataPreprocessor:
    """
    Applies common preprocessing steps:
    - Resize to configured dimensions (if set)
    - Convert to RGB (YOLO expects RGB)
    - Optionally apply histogram equalization for contrast improvement
    - Normalize pixel values to [0, 1] float32
    """

    def __init__(self, target_width: int | None = None, target_height: int | None = None, apply_hist_eq: bool = False):
        self.target_width = target_width
        self.target_height = target_height
        self.apply_hist_eq = apply_hist_eq

    def preprocess(self, frame: np.ndarray) -> np.ndarray:
        """Return a pre‑processed frame ready for model inference."""
        # Resize if dimensions are provided
        if self.target_width and self.target_height:
            frame = cv2.resize(frame, (self.target_width, self.target_height))

        # Convert BGR to RGB (YOLO works with RGB)
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        # Optional histogram equalization on the V channel (HSV) to boost contrast
        if self.apply_hist_eq:
            hsv = cv2.cvtColor(rgb, cv2.COLOR_RGB2HSV)
            h, s, v = cv2.split(hsv)
            v_eq = cv2.equalizeHist(v)
            hsv_eq = cv2.merge([h, s, v_eq])
            rgb = cv2.cvtColor(hsv_eq, cv2.COLOR_HSV2RGB)

        # Normalise pixel range to [0, 1] as float32
        normalized = rgb.astype(np.float32) / 255.0
        return normalized
