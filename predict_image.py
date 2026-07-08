from ultralytics import YOLO
import cv2

# Memuat model hasil training
model = YOLO("models/best.pt")

# Lokasi gambar yang akan diuji
image_path = "screenshots/50000.jpeg"

# Melakukan inferensi
results = model.predict(
    source=image_path,
    conf=0.80,
    save=False
)

# Mengambil hasil pertama
result = results[0]

# Menggambar hasil deteksi
annotated = result.plot()

# Menampilkan gambar
cv2.imshow("NetraCash Detection", annotated)

print("=" * 40)

for box in result.boxes:

    cls = int(box.cls[0])

    conf = float(box.conf[0])

    label = model.names[cls]

    print(f"Nominal : {label}")
    print(f"Confidence : {conf:.2f}")
    print("-" * 40)

cv2.waitKey(0)
cv2.destroyAllWindows()