import pydicom
import numpy as np

class DicomLoader:
    def __init__(self, file_path):
        self.file_path = file_path

    def get_pixels(self):
        """Reads the DICOM file and returns the pixel data."""
        try:
            ds = pydicom.dcmread(self.file_path)
            # The actual image data is stored in .pixel_array
            return ds.pixel_array.astype(np.float32)
        except Exception as e:
            print(f"Error reading DICOM: {e}")
            return None