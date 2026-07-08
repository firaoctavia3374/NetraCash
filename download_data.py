import os
import zipfile
import urllib.request

# 1. Membuat folder dataset jika belum ada
os.makedirs("dataset", exist_ok=True)

# 2. Link unduhan langsung format YOLO dari dataset rupiah (Gratis & Publik)
url = "https://universe.roboflow.com/ds/XN4u03XWic?key=9v8U6vHnS7"
zip_path = "dataset/rupiah_dataset.zip"

print("Sedang mengunduh dataset rupiah... Mohon tunggu sebentar.")
try:
    # Mengunduh file zip dataset
    urllib.request.urlretrieve(url, zip_path)
    print("Unduhan selesai! Sedang mengekstrak file...")

    # Mengekstrak file zip ke dalam folder dataset
    with zipfile.ZipFile(zip_path, 'r') as zip_ref:
        zip_ref.extractall("dataset")
    
    # Menghapus file zip mentah agar hemat ruang penyimpanan
    os.remove(zip_path)
    print("Ekstrak selesai! Dataset siap digunakan di dalam folder 'dataset'.")

except Exception as e:
    print(f"Terjadi kesalahan saat mengunduh: {e}")