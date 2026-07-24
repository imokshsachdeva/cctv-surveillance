"""
Alert System to handle logging and notifications.
"""
import logging
import winsound
import time
from config import cfg

class AlertSystem:
    def __init__(self):
        # Configure logging
        logging.basicConfig(
            filename=cfg.ALERT_LOG_PATH,
            level=logging.INFO,
            format='%(asctime)s - THREAT DETECTED - %(message)s'
        )
        self.last_beep = 0
        
    def trigger_alert(self, threats):
        """
        Log threats and trigger audible alerts if threats are present.
        """
        if not threats:
            return
            
        for threat in threats:
            msg = f"{threat['type'].upper()} (Confidence: {threat['confidence']:.2f})"
            logging.info(msg)
            print(f"[ALERT] {msg}")
            
        # Rate limit beep so it doesn't spam too much
        current_time = time.time()
        if current_time - self.last_beep > 1.0:
            try:
                winsound.Beep(cfg.BEEP_FREQUENCY, cfg.BEEP_DURATION_MS)
                self.last_beep = current_time
            except Exception as e:
                print(f"Failed to play beep: {e}")
