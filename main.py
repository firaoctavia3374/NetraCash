import cv2
import time
from ultralytics import YOLO
import os
import tkinter as tk # Mengambil ukuran resolusi layar perangkat

from config import *
from utils import format_label, get_voice
from stability import StabilityFilter
from voice_manager import VoiceManager
from tts import speak
from ui import draw_panel
from logger import init_logger, save_detection

# Load Model
model = YOLO(MODEL_PATH)

# Webcam
cap = cv2.VideoCapture(CAMERA_INDEX)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, FRAME_WIDTH)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, FRAME_HEIGHT)

# Inisialisasi Logger
init_logger()

# Membuat folder output jika belum ada
os.makedirs("output", exist_ok=True)

# Filter & Voice Management
stability = StabilityFilter(STABILITY_FRAMES)
voice = VoiceManager(cooldown=VOICE_COOLDOWN)

# --- DETEKSI UKURAN LAYAR PERANGKAT ---
root = tk.Tk()
SCREEN_WIDTH = root.winfo_screenwidth()
SCREEN_HEIGHT = root.winfo_screenheight()
root.destroy()

# Atur ukuran tampilan (contoh: 75% dari layar perangkat)
TARGET_WIDTH = int(SCREEN_WIDTH * 0.75)
TARGET_HEIGHT = int(SCREEN_HEIGHT * 0.75)

prev_time = time.time()

print("NetraCash Running...")
print(f"Ukuran Layar Perangkat: {SCREEN_WIDTH}x{SCREEN_HEIGHT}")
print(f"Ukuran Window Disesuaikan: {TARGET_WIDTH}x{TARGET_HEIGHT}")
print("Tekan S untuk Simpan Gambar, Q untuk keluar.")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    results = model.predict(frame, conf=CONFIDENCE_THRESHOLD, verbose=False)
    result = results[0]

    # Inisialisasi status awal frame
    status = "🔴 NO MONEY"
    display_label = "-"
    display_conf = 0
    detected_label = None  
    detected_conf = 0 

    # Cek apakah ada objek yang terdeteksi
    if len(result.boxes) > 0:
        for box in result.boxes:
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            conf = float(box.conf[0])
            cls = int(box.cls[0])
            label = model.names[cls]
            label = format_label(label)

            # Update data display untuk panel UI
            display_label = label
            display_conf = conf * 100

            stable = stability.update(label)

            if stable:
                status = "🟢 STABLE"  
                detected_label = label  
                detected_conf = conf * 100  
            else:
                status = "🟡 DETECTING"  

            # Bounding Box
            cv2.rectangle(frame, (x1, y1), (x2, y2), BOX_COLOR, 3)

            # Label Background
            cv2.rectangle(frame, (x1, y1 - 70), (x1 + 260, y1), BOX_COLOR, -1)

            cv2.putText(frame, label, (x1 + 10, y1 - 40), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 0, 0), 2)
            cv2.putText(frame, f"{conf*100:.1f}%", (x1 + 10, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 0), 2)
            
            # Kita break di box pertama untuk menghindari multi-detection yang merusak filter stabilitas
            break
    else:
        # PENTING: Reset filter stabilitas dengan mengirimkan None jika tidak ada uang di frame
        stability.update(None)

    # Hitung FPS awal sebelum proses TTS blocking
    current_time = time.time()
    time_diff = current_time - prev_time
    fps = 1 / time_diff if time_diff > 0 else 0
    prev_time = current_time

    # Gambar UI Panel
    draw_panel(frame, fps, status, display_label, display_conf)
    
    # --- PROSES RESIZE OTOMATIS DISINI ---
    resized_frame = cv2.resize(frame, (TARGET_WIDTH, TARGET_HEIGHT))
    cv2.imshow(WINDOW_NAME, resized_frame)

    # Logika Suara & Logger (Hanya berbunyi jika status benar-benar STABLE)
    if ENABLE_VOICE and detected_label and (status == "🟢 STABLE"):
        if voice.can_speak(detected_label):
            save_detection(detected_label, detected_conf)
            speak(get_voice(detected_label))
            
            # RESET TIME setelah proses suara selesai agar FPS frame berikutnya tidak drop/rusak
            prev_time = time.time() 

    # Logika tombol keyboard
    key = cv2.waitKey(1) & 0xFF
    if key == ord("s"):
        filename = f"output/detection_{int(time.time())}.jpg"
        # Tetap simpan frame ukuran asli agar kualitas gambar bagus
        cv2.imwrite(filename, frame) 
        print("Screenshot disimpan :", filename)
    elif key == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()