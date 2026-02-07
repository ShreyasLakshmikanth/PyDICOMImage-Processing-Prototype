import pydicom

# Point this to your file
file_path = "/Users/shreyasl/Desktop/Xray_project/Xray_Samples/series-000001/image-000001.dcm"

try:
    ds = pydicom.dcmread(file_path)
    print("--- SCAN PASSPORT ---")
    print(f"Modality:    {ds.get('Modality', 'Unknown')} (Should be MR)")
    print(f"Body Part:   {ds.get('BodyPartExamined', 'Unknown')}")
    print(f"Study Desc:  {ds.get('StudyDescription', 'Unknown')}")
    print(f"Series Desc: {ds.get('SeriesDescription', 'Unknown')}")
    print(f"Image Size:  {ds.Rows} x {ds.Columns}")
except Exception as e:
    print(f"Could not read metadata: {e}")
