import numpy as np
import cv2

class XRayDetector:
    def __init__(self, resolution=(1024, 1024)):
        self.resolution = resolution

    def capture_frame(self, anomaly=False):
        """Simulates a 16-bit raw X-ray frame."""
        # Create base noise (Dark Current)
        frame = np.random.randint(500, 600, self.resolution, dtype=np.uint16)
        
        if anomaly:
            # Inject a 'tumor' or 'defect' (a bright spot)
            cv2.circle(frame, (512, 512), 20, 55000, -1) 
            
        return frame
