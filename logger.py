import csv
import os
from datetime import datetime

LOG_DIR = "output/logs"
LOG_FILE = os.path.join(LOG_DIR, "detection_log.csv")

os.makedirs(LOG_DIR, exist_ok=True)

def init_logger():
    if not os.path.exists(LOG_FILE):
        with open(LOG_FILE, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow([
                "Tanggal",
                "Waktu",
                "Nominal",
                "Confidence (%)"
            ])

def save_detection(label, confidence):
    with open(LOG_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        now = datetime.now()
        writer.writerow([
            now.strftime("%d-%m-%Y"),
            now.strftime("%H:%M:%S"),
            label,
            round(confidence, 2)
        ])