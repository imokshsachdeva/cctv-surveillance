"""
Event Analyzer module to determine if detections constitute threats.
"""
from config import cfg

class EventAnalyzer:
    def __init__(self):
        self.threat_classes = cfg.THREAT_CLASSES
        self.fall_ratio_threshold = cfg.FALL_RATIO_THRESHOLD
        
    def analyze(self, detections):
        """
        Analyze detections to identify threats.
        Returns a list of identified threats.
        """
        threats = []
        for det in detections:
            cls_name = det["class_name"]
            bbox = det["bbox"]
            conf = det["confidence"]
            
            # Direct threat matching
            if cls_name in self.threat_classes:
                if cls_name != "person":
                    threats.append({
                        "type": cls_name,
                        "confidence": conf,
                        "bbox": bbox
                    })
                else:
                    # Check for fall detection using heuristic (width/height ratio)
                    x1, y1, x2, y2 = bbox
                    width = x2 - x1
                    height = y2 - y1
                    
                    if height > 0:
                        ratio = width / height
                        if ratio > self.fall_ratio_threshold:
                            threats.append({
                                "type": "person_fall",
                                "confidence": conf,
                                "bbox": bbox
                            })
                            
        return threats
