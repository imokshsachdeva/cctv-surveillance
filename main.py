"""
Main execution script for the AI CCTV Surveillance System.
"""
import sys
import time
import cv2
import collections
from modules.video_capture import VideoCapture, VideoCaptureError
from modules.object_detector import ObjectDetector, YOLODetectorError
from modules.event_analyzer import EventAnalyzer
from modules.alert_system import AlertSystem
from modules.visualizer import Visualizer
from config import cfg

def main():
    print("Starting AI CCTV Surveillance System...")
    
    try:
        # Initialize components
        cap = VideoCapture(cfg.VIDEO_SOURCE)
        detector = ObjectDetector()
        analyzer = EventAnalyzer()
        alerts = AlertSystem()
        visualizer = Visualizer()
    except Exception as e:
        print(f"Initialization Error: {e}")
        sys.exit(1)
        
    # FPS tracking
    fps_buffer = collections.deque(maxlen=cfg.FPS_BUFFER_SIZE)
    
    print("System initialized successfully. Press 'q' to quit.")
    
    try:
        while True:
            start_time = time.time()
            
            # 1. Capture frame
            try:
                _, frame = cap.read()
            except VideoCaptureError as e:
                print(f"Error reading frame: {e}")
                break
                
            # 2. Run object detection
            try:
                detections = detector.detect(frame)
            except YOLODetectorError as e:
                print(f"Detection Error: {e}")
                continue
                
            # 3. Analyze events/threats
            threats = analyzer.analyze(detections)
            
            # 4. Trigger alerts if necessary
            alerts.trigger_alert(threats)
            
            # 5. Visualize results
            end_time = time.time()
            processing_time = end_time - start_time
            fps = 1.0 / processing_time if processing_time > 0 else 0
            fps_buffer.append(fps)
            avg_fps = sum(fps_buffer) / len(fps_buffer)
            
            rendered_frame = visualizer.draw(frame, detections, threats, avg_fps)
            
            # Display
            cv2.imshow("AI CCTV Surveillance System", rendered_frame)
            
            # Check for quit
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
                
    except KeyboardInterrupt:
        print("\nStopping system...")
    finally:
        cap.release()
        cv2.destroyAllWindows()
        print("System shutdown complete.")

if __name__ == "__main__":
    main()
