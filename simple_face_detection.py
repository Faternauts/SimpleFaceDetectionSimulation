"""
Simple Face Detection Test
Program sederhana untuk test face detection tanpa menu kompleks
"""

import cv2
import os

# Suppress OpenCV warnings
import warnings
warnings.filterwarnings('ignore')

# Set OpenCV logging level to suppress warnings
import logging
logging.getLogger('cv2').setLevel(logging.ERROR)

def main():
    print("=== SIMPLE FACE DETECTION TEST ===")
    print("Tekan SPACE untuk beralih antara webcam test dan face detection")
    print("Tekan 'q' untuk keluar\n")
    
    # Check if cascade file exists
    cascade_file = "haarcascade_frontalface_default.xml"
    if not os.path.exists(cascade_file):
        print(f"ERROR: File {cascade_file} tidak ditemukan!")
        print("Program akan berjalan dalam mode webcam test saja.")
        face_cascade = None
    else:
        face_cascade = cv2.CascadeClassifier(cascade_file)
        if face_cascade.empty():
            print("ERROR: Tidak dapat memuat Haar Cascade")
            face_cascade = None
        else:
            print("✓ Haar Cascade loaded successfully")
    
    # Initialize webcam with different backends
    cap = None
    backends = [cv2.CAP_DSHOW, cv2.CAP_ANY]  # Try DirectShow first, then any
    
    for backend in backends:
        try:
            cap = cv2.VideoCapture(0, backend)
            if cap.isOpened():
                print(f"✓ Webcam opened with backend: {backend}")
                break
        except:
            continue
    
    if cap is None or not cap.isOpened():
        print("ERROR: Tidak dapat mengakses webcam")
        return
    
    # Set camera properties for better performance
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
    cap.set(cv2.CAP_PROP_FPS, 30)
    
    face_detection_mode = True if face_cascade is not None else False
    
    print(f"Mode: {'Face Detection' if face_detection_mode else 'Webcam Only'}")
    print("Controls:")
    print("- SPACE: Toggle mode (jika haar cascade tersedia)")
    print("- 'q': Keluar")
    
    while True:
        ret, frame = cap.read()
        
        if not ret:
            print("Error: Cannot read frame")
            break
        
        if face_detection_mode and face_cascade is not None:
            # Face detection mode
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            
            # Detect faces
            faces = face_cascade.detectMultiScale(
                gray,
                scaleFactor=1.1,
                minNeighbors=5,
                minSize=(30, 30)
            )
            
            # Draw rectangles around faces
            for (x, y, w, h) in faces:
                cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 0, 255), 2)
                cv2.putText(frame, 'Face', (x, y-10), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 0, 255), 2)
            
            # Display face count
            cv2.putText(frame, f'Faces: {len(faces)}', (10, 30),
                       cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
            
            window_title = 'Face Detection - SPACE: toggle mode, Q: quit'
        else:
            # Webcam only mode
            window_title = 'Webcam Test - SPACE: toggle mode, Q: quit'
        
        # Display mode indicator
        mode_text = "FACE DETECTION" if face_detection_mode else "WEBCAM ONLY"
        cv2.putText(frame, mode_text, (10, frame.shape[0] - 20),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        
        cv2.imshow(window_title, frame)
        
        # Handle key presses
        key = cv2.waitKey(1) & 0xFF
        if key == ord('q'):
            break
        elif key == ord(' ') and face_cascade is not None:  # Spacebar
            face_detection_mode = not face_detection_mode
            print(f"Switched to: {'Face Detection' if face_detection_mode else 'Webcam Only'}")
    
    cap.release()
    cv2.destroyAllWindows()
    print("Program selesai!")

if __name__ == "__main__":
    main()
