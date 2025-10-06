import cv2
import warnings

# Suppress OpenCV warnings
warnings.filterwarnings('ignore')
cv2.setLogLevel(0)  # Disable OpenCV logging

def main():
    """
    Program sederhana untuk mengecek apakah webcam dapat diakses
    """
    print("Testing webcam access...")
    print("Note: Warning GStreamer dapat diabaikan, ini normal di Windows\n")
    
    # Inisialisasi webcam (ID 0 untuk webcam default)
    # Menggunakan DirectShow backend untuk kompatibilitas Windows yang lebih baik
    # Jika Anda memiliki lebih dari satu webcam, coba ubah angka 0 ke 1, 2, dst.
    cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
    
    if not cap.isOpened():
        print("Mencoba metode alternatif...")
        cap = cv2.VideoCapture(0)  # Fallback to default backend
        
    if not cap.isOpened():
        print("Error: Cannot access webcam")
        print("Pastikan:")
        print("1. Webcam terhubung dengan benar")
        print("2. Tidak ada aplikasi lain yang menggunakan webcam")
        print("3. Driver webcam sudah terinstall")
        print("4. Coba restart aplikasi atau komputer")
        return
    
    print("Webcam berhasil diakses!")
    print("Window akan muncul menampilkan video real-time")
    print("Tekan 'q' untuk keluar")
    
    while True:
        # Baca frame dari webcam
        ret, frame = cap.read()
        
        if not ret:
            print("Error: Cannot read frame from webcam")
            break
        
        # Tampilkan frame
        cv2.imshow('Webcam Test - Press q to quit', frame)
        
        # Keluar jika tombol 'q' ditekan
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
    # Bersihkan resource
    cap.release()
    cv2.destroyAllWindows()
    print("Webcam test completed successfully!")

if __name__ == "__main__":
    main()
