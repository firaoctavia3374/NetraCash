from ultralytics import YOLO

# 1. Mengambil model lama Anda
model = YOLO("models/best.pt")

# 2. Proses mengubah format secara sistem (bukan ganti nama)
model.export(format="tflite", imgsz=320)

print("Proses ekspor selesai! Cek folder models/ Anda.")