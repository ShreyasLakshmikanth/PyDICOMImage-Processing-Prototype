import pytest
import numpy as np
from core.evaluator import find_anomalies

def test_anomaly_detection_sensitivity():
    # 1. Create a "Noisy" Background (Standard Deviation ~28)
    # Real X-rays are never perfectly smooth!
    faint_image = np.random.randint(950, 1050, (100, 100), dtype=np.uint16)
    
    # 2. Inject the Faint Anomaly
    # It is buried in the noise range, but slightly brighter
    faint_image[50, 50] = 1100  
    
    # TEST 1: The "Lazy Doctor" (Low Sensitivity / High Multiplier)
    # Multiplier 5.0 -> Threshold approx 1140
    # Anomaly (1100) < Threshold (1140) -> Should NOT be found
    assert len(find_anomalies(faint_image, sensitivity_multiplier=5.0)) == 0
    
    # TEST 2: The "Deep Scan" (High Sensitivity / Low Multiplier)
    # Multiplier 0.1 -> Threshold approx 1005
    # Anomaly (1100) > Threshold (1005) -> SHOULD be found
    assert len(find_anomalies(faint_image, sensitivity_multiplier=0.1)) > 0