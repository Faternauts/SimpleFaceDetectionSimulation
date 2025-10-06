import cv2
import warnings

# Suppress warnings
warnings.filterwarnings('ignore')
cv2.setLogLevel(0)

def test_opencv():
    """
    Test sederhana untuk memastikan OpenCV berfungsi
    """
    print("Testing OpenCV installation...")
    print(f"OpenCV version: {cv2.__version__}")
    
    # Test VideoCapture initialization
    print("\nTesting webcam access...")
    try:
        # Try DirectShow first (Windows optimized)
        cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
        
        if not cap.isOpened():
            print("DirectShow failed, trying default backend...")
            cap = cv2.VideoCapture(0)
            
        if cap.isOpened():
            print("✓ Webcam berhasil diakses!")
            
            # Test reading a frame
            ret, frame = cap.read()
            if ret:
                print(f"✓ Frame berhasil dibaca! Resolusi: {frame.shape[1]}x{frame.shape[0]}")
            else:
                print("✗ Gagal membaca frame dari webcam")
                
            cap.release()
        else:
            print("✗ Tidak dapat mengakses webcam")
            
    except Exception as e:
        print(f"✗ Error: {e}")
    
    # Test Haar Cascade file
    print("\nTesting Haar Cascade file...")
    import os
    cascade_file = "haarcascade_frontalface_default.xml"
    
    if os.path.exists(cascade_file):
        print(f"✓ File {cascade_file} ditemukan")
        
        # Test loading the cascade
        try:
            face_cascade = cv2.CascadeClassifier(cascade_file)
            if not face_cascade.empty():
                print("✓ Haar Cascade berhasil dimuat")
            else:
                print("✗ Haar Cascade tidak dapat dimuat")
        except Exception as e:
            print(f"✗ Error loading cascade: {e}")
    else:
        print(f"✗ File {cascade_file} tidak ditemukan")
        
    print("\nTest selesai!")

if __name__ == "__main__":
    test_opencv()
