import cv2
import numpy as np
import os
from core.evaluator import find_anomalies, get_displayable_image

# 1. Imports and Fallback Logic
try:
    from hardware.dcm_loader import DicomLoader
    HAS_DICOM_LOADER = True
except ImportError:
    from hardware.detector_mock import XRayDetector
    HAS_DICOM_LOADER = False

def nothing(x):
    pass

def run_diagnostic_station():
    # 2. FILE PATH - Update this if your file moved!
    dicom_path = "/Users/shreyasl/Desktop/Xray_project/Xray_Samples/series-000001/image-000001.dcm"
    
    # 3. DATA SELECTION (Fixed Indentation)
    if HAS_DICOM_LOADER and os.path.exists(dicom_path):
        print(f"--- Loading Real Clinical Data ---")
        loader = DicomLoader(dicom_path)
        raw_frame = loader.get_pixels()
    else:
        print("--- No DICOM found. Starting Hardware Simulator (Mock) ---")
        from hardware.detector_mock import XRayDetector
        detector = XRayDetector()
        raw_frame = detector.capture_frame(anomaly=True)

    # 4. CREATE THE INTERACTIVE GUI
    win_name = "Siemens Healthineers - Diagnostic Workstation"
    cv2.namedWindow(win_name, cv2.WINDOW_NORMAL)

    # Initial stats for sliders
    img_mean = int(np.mean(raw_frame))
    
    # Dials: Center, Width, and Sensitivity
    cv2.createTrackbar("Center (Brightness)", win_name, img_mean, 65535, nothing)
    cv2.createTrackbar("Width (Contrast)", win_name, 2000, 20000, nothing)
    cv2.createTrackbar("AI Sensitivity", win_name, 3, 10, nothing)

    print("Station Live. Use Sliders. Press 'q' to exit.")

    while True:
        wc = cv2.getTrackbarPos("Center (Brightness)", win_name)
        ww = cv2.getTrackbarPos("Width (Contrast)", win_name)
        sens = cv2.getTrackbarPos("AI Sensitivity", win_name)

        # AI Evaluation
        multiplier = max(0.1, float(sens))
        anomalies = find_anomalies(raw_frame, sensitivity_multiplier=multiplier)

        # Rendering (Windowing/Leveling)
        ww = max(1, ww) 
        display_img = get_displayable_image(raw_frame, window_center=wc, window_width=ww)
        
        # Convert to color for RED boxes
        color_view = cv2.cvtColor(display_img, cv2.COLOR_GRAY2BGR)

        for i, cnt in enumerate(anomalies):
            x, y, w, h = cv2.boundingRect(cnt)
            cv2.rectangle(color_view, (x, y), (x + w, y + h), (0, 0, 255), 2)
            cv2.putText(color_view, f"ROI {i+1}", (x, y-10), 
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 255), 1)

        cv2.imshow(win_name, color_view)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cv2.destroyAllWindows()

if __name__ == "__main__":
    run_diagnostic_station()