import urllib.request
import os

def download_haar_cascade():
    """
    Script untuk mendownload file haarcascade_frontalface_default.xml
    """
    url = "https://raw.githubusercontent.com/opencv/opencv/4.x/data/haarcascades/haarcascade_frontalface_default.xml"
    filename = "haarcascade_frontalface_default.xml"
    
    print("Mendownload haarcascade_frontalface_default.xml...")
    
    try:
        # Download file
        urllib.request.urlretrieve(url, filename)
        print(f"✓ File {filename} berhasil didownload!")
        
        # Cek apakah file benar-benar ada dan tidak kosong
        if os.path.exists(filename) and os.path.getsize(filename) > 0:
            print(f"✓ File {filename} tersedia dan siap digunakan")
            print(f"  Ukuran file: {os.path.getsize(filename)} bytes")
        else:
            print("✗ Error: File yang didownload kosong atau tidak valid")
            
    except Exception as e:
        print(f"✗ Error saat mendownload file: {e}")
        print("\nAlternatif:")
        print("1. Download manual dari:")
        print("   https://github.com/opencv/opencv/blob/4.x/data/haarcascades/haarcascade_frontalface_default.xml")
        print("2. Klik 'Raw' dan save as 'haarcascade_frontalface_default.xml'")
        print("3. Letakkan file di folder yang sama dengan script Python")

if __name__ == "__main__":
    download_haar_cascade()
