import cv2
import sys
import os
import warnings

# Suppress OpenCV warnings
warnings.filterwarnings('ignore')
cv2.setLogLevel(0)  # Disable OpenCV logging

def check_webcam():
    """
    Fungsi untuk mengecek apakah webcam dapat diakses
    """
    print("Checking webcam access...")
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("Error: Cannot access webcam")
        return False
    
    print("Webcam access successful!")
    cap.release()
    return True

def download_cascade_file():
    """
    Informasi untuk download file Haar Cascade
    """
    cascade_file = "haarcascade_frontalface_default.xml"
    
    if not os.path.exists(cascade_file):
        print(f"File {cascade_file} tidak ditemukan!")
        print("Silakan download dari:")
        print("https://github.com/opencv/opencv/blob/4.x/data/haarcascades/haarcascade_frontalface_default.xml")
        print("Dan letakkan file tersebut di folder yang sama dengan script ini")
        return False
    
    return True

def face_detection():
    """
    Fungsi utama untuk deteksi wajah real-time
    """
    # Cek file Haar Cascade
    if not download_cascade_file():
        return
    
    # Load Haar Cascade classifier
    face_cascade = cv2.CascadeClassifier('haarcascade_frontalface_default.xml')
    
    if face_cascade.empty():
        print("Error: Tidak dapat memuat Haar Cascade classifier")
        return
    
    # Inisialisasi webcam dengan DirectShow backend untuk Windows
    cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
    
    if not cap.isOpened():
        print("Mencoba metode alternatif...")
        cap = cv2.VideoCapture(0)  # Fallback to default
        
    if not cap.isOpened():
        print("Error: Tidak dapat mengakses webcam")
        return
    
    print("Face Detection dimulai...")
    print("Tekan 'q' untuk keluar")
    
    while True:
        # Baca frame dari webcam
        ret, frame = cap.read()
        
        if not ret:
            print("Error: Tidak dapat membaca frame dari webcam")
            break
        
        # Konversi ke grayscale untuk deteksi wajah
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        
        # Deteksi wajah
        faces = face_cascade.detectMultiScale(
            gray,
            scaleFactor=1.1,
            minNeighbors=5,
            minSize=(30, 30),
            flags=cv2.CASCADE_SCALE_IMAGE
        )
        
        # Gambar bounding box untuk setiap wajah yang terdeteksi
        for (x, y, w, h) in faces:
            cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 0, 255), 2)
            
            # Tambahkan label "Face" di atas bounding box
            cv2.putText(frame, 'Face', (x, y-10), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 0, 255), 2)
        
        # Tampilkan informasi jumlah wajah yang terdeteksi
        cv2.putText(frame, f'Faces detected: {len(faces)}', (10, 30),
                   cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        
        # Tampilkan frame
        cv2.imshow('Face Detection - Press q to quit', frame)
        
        # Keluar jika tombol 'q' ditekan
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
    # Bersihkan resource
    cap.release()
    cv2.destroyAllWindows()
    print("Face Detection selesai")

def webcam_check():
    """
    Fungsi untuk mengecek webcam (sesuai dengan webcam-check.py)
    """
    print("Testing webcam...")
    print("Note: Peringatan GStreamer dapat diabaikan, ini normal di Windows")
    
    # Try different backends for better compatibility
    cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)  # DirectShow backend for Windows
    
    if not cap.isOpened():
        print("Trying alternative method...")
        cap = cv2.VideoCapture(0)  # Fallback to default
        
    if not cap.isOpened():
        print("Error: Cannot access webcam")
        print("Troubleshooting:")
        print("1. Pastikan webcam tidak digunakan aplikasi lain")
        print("2. Coba restart webcam atau komputer")
        print("3. Periksa driver webcam")
        return
    
    print("Webcam test started. Press 'q' to quit")
    
    while True:
        ret, frame = cap.read()
        
        if not ret:
            print("Error: Cannot read frame from webcam")
            break
        
        cv2.imshow('Webcam Test - Press q to quit', frame)
        
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
    cap.release()
    cv2.destroyAllWindows()
    print("Webcam test completed")

def main():
    """
    Fungsi utama dengan menu pilihan
    """
    print("="*50)
    print("FACE DETECTION PROGRAM")
    print("="*50)
    print("1. Test Webcam")
    print("2. Run Face Detection")
    print("3. Check System Requirements")
    print("4. Exit")
    print("="*50)
    
    while True:
        choice = input("\nPilih menu (1-4): ").strip()
        
        if choice == '1':
            webcam_check()
        elif choice == '2':
            face_detection()
        elif choice == '3':
            print("\nSystem Requirements:")
            print("- Python >= 3.8")
            print("- OpenCV (opencv-python)")
            print("- Webcam yang berfungsi")
            print("- File haarcascade_frontalface_default.xml")
            print("\nInstall OpenCV dengan:")
            print("pip install opencv-python")
            print("atau")
            print("conda install -c conda-forge opencv")
        elif choice == '4':
            print("Terima kasih! Program selesai.")
            break
        else:
            print("Pilihan tidak valid. Silakan pilih 1-4.")

if __name__ == "__main__":
    main()