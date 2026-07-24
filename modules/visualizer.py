"""
Visualizer module for rendering detections and alerts on video frames.
"""
import cv2
import numpy as np

class Visualizer:
    def __init__(self):
        # Color mapping for different threat types
        self.colors = {
            "fire": (0, 0, 255),       # Red
            "smoke": (128, 128, 128),  # Gray
            "knife": (0, 255, 255),    # Yellow
            "gun": (0, 165, 255),      # Orange
            "person": (255, 0, 0),     # Blue
            "violence": (0, 0, 255),   # Red
            "person_fall": (0, 0, 255) # Red
        }
        self.default_color = (0, 255, 0) # Green

    def draw(self, frame: np.ndarray, detections: list, threats: list, fps: float = 0.0) -> np.ndarray:
        """
        Draw bounding boxes, labels, and alerts on the frame.
        """
        rendered_frame = frame.copy()
        
        # Draw basic detections
        for det in detections:
            cls_name = det["class_name"]
            x1, y1, x2, y2 = det["bbox"]
            conf = det["confidence"]
            
            # Default box color
            color = self.colors.get(cls_name, self.default_color)
            
            # If this detection is in threats, highlight it
            is_threat = any(t["bbox"] == (x1, y1, x2, y2) for t in threats)
            if is_threat:
                color = (0, 0, 255) # Force red for active threats
                thickness = 3
            else:
                thickness = 2
                
            cv2.rectangle(rendered_frame, (x1, y1), (x2, y2), color, thickness)
            
            label = f"{cls_name} {conf:.2f}"
            if is_threat:
                # Replace label with specific threat type if it's a fall
                for t in threats:
                    if t["bbox"] == (x1, y1, x2, y2):
                        label = f"THREAT: {t['type'].upper()} {conf:.2f}"
                        break
                        
            cv2.putText(rendered_frame, label, (x1, y1 - 10), 
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 2)
                        
        # Global threat warning text
        if threats:
            cv2.putText(rendered_frame, "WARNING: SECURITY THREAT DETECTED", 
                        (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1.0, (0, 0, 255), 3)
                        
        # Draw FPS
        cv2.putText(rendered_frame, f"FPS: {fps:.1f}", (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
                    
        return rendered_frame
