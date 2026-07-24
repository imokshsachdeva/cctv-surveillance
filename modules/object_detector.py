"""
YOLOv8 wrapper for object detection.
"""
import numpy as np
from ultralytics import YOLO
import cv2
from config import cfg

class YOLODetectorError(Exception):
    pass

class ObjectDetector:
    def __init__(self):
        try:
            model_path = cfg.YOLO_MODEL_PATH if cfg.YOLO_MODEL_PATH else "yolov8n.pt"
            self.model = YOLO(model_path)
            self.threat_classes = cfg.THREAT_CLASSES
            self.conf_threshold = cfg.CONFIDENCE_THRESHOLD
            
            # Map names to their indices in the model
            self.class_names = self.model.names
            
        except Exception as e:
            raise YOLODetectorError(f"Failed to load YOLO model: {e}")
            
    def detect(self, frame: np.ndarray):
        """
        Run inference on a single frame.
        """
        try:
            # YOLOv8 expects RGB images
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            results = self.model(rgb_frame, verbose=False, conf=self.conf_threshold)[0]
            
            detections = []
            for box in results.boxes:
                cls_id = int(box.cls[0])
                cls_name = self.class_names[cls_id]
                conf = float(box.conf[0])
                
                # Get bounding box coordinates
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                
                detections.append({
                    "class_name": cls_name,
                    "confidence": conf,
                    "bbox": (x1, y1, x2, y2)
                })
                
            return detections
            
        except Exception as e:
            raise YOLODetectorError(f"Detection failed: {e}")
