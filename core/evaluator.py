import cv2
import numpy as np

def calculate_noise_floor(image):
    """Calculates the standard deviation of the image to find the 'Noise Floor'."""
    return np.std(image)

def find_anomalies(image, sensitivity_multiplier=3.0):
    """
    Detects anomalies by looking for pixels that deviate significantly 
    from the average intensity.
    """
    mean = np.mean(image)
    std = np.std(image)
    
    # Threshold = Mean + (Multiplier * Standard Deviation)
    # Higher multiplier = lower tolerance (stricter)
    # Lower multiplier = higher tolerance (more sensitive/deep scan)
    threshold = mean + (sensitivity_multiplier * std)
    
    # Create a binary mask of anomalies
    _, mask = cv2.threshold(image.astype(np.float32), threshold, 255, cv2.THRESH_BINARY)
    
    # Find contours (the shapes of the anomalies)
    contours, _ = cv2.findContours(mask.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    return contours

def get_displayable_image(image, window_center=None, window_width=None):
    """
    Converts 16-bit data to 8-bit for the GUI.
    If no window is provided, it performs a simple Min-Max normalization.
    """
    if window_center and window_width:
        img_min = window_center - window_width // 2
        img_max = window_center + window_width // 2
        image = np.clip(image, img_min, img_max)
    
    return cv2.normalize(image, None, 0, 255, cv2.NORM_MINMAX, dtype=cv2.CV_8U)
