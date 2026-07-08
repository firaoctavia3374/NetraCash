from ultralytics import YOLO
import cv2
import time

from config import *
from utils import format_label
from stability import StabilityFilter

model = YOLO(MODEL_PATH)
filter = StabilityFilter(STABILITY_FRAMES)

cap = cv2.VideoCapture(CAMERA_INDEX)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, FRAME_WIDTH)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, FRAME_HEIGHT)

if not cap.isOpened():
    print("Webcam gagal dibuka.")
    exit()

print("NetraCash Uji Coba Berjalan...")
print("Tekan tombol Q untuk keluar.\n")

prev_time = time.time()

while True:
    ret, frame = cap.read()
    if not ret:
        break

    results = model.predict(frame, conf=CONFIDENCE_THRESHOLD, verbose=False)
    result = results[0]

    current_time = time.time()
    fps = 1 / (current_time - prev_time) if (current_time - prev_time) > 0 else 0
    prev_time = current_time

    status = "DETECTING" 

    for box in result.boxes:
        x1, y1, x2, y2 = map(int, box.xyxy[0])
        conf = float(box.conf[0])
        cls = int(box.cls[0])
        label = model.names[cls]
        label = format_label(label)

        stable = filter.update(label)
        status = "STABLE" if stable else "DETECTING"

        # Bounding Box & Label
        cv2.rectangle(frame, (x1, y1), (x2, y2), BOX_COLOR, 3)
        cv2.rectangle(frame, (x1, y1 - 70), (x1 + 250, y1), BOX_COLOR, -1)
        cv2.putText(frame, label, (x1 + 10, y1 - 40), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 0, 0), 2)
        cv2.putText(frame, f"Confidence : {conf*100:.1f}%", (x1 + 10, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 0), 2)

    cv2.putText(frame, f"FPS : {fps:.2f}", (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
    cv2.putText(frame, f"Status : {status}", (20, 80), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 0), 2)

    cv2.imshow("NetraCash Test", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()