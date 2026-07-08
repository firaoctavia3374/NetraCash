import cv2
from config import PANEL_COLOR, TEXT_COLOR

def draw_panel(frame, fps, status, label, confidence):
    # Menggambar kotak background panel di pojok kiri atas
    cv2.rectangle(frame, (0, 0), (430, 180), PANEL_COLOR, -1)

    cv2.putText(
        frame,
        "NETRACASH AI",
        (20, 35),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.9,
        (0, 255, 255),
        2
    )

    cv2.putText(
        frame,
        f"Status : {status}",
        (20, 70),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.65,
        TEXT_COLOR,
        2
    )

    cv2.putText(
        frame,
        f"Nominal : {label}",
        (20, 100),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.65,
        TEXT_COLOR,
        2
    )

    cv2.putText(
        frame,
        f"Confidence : {confidence:.1f}%",
        (20, 130),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.65,
        TEXT_COLOR,
        2
    )

    cv2.putText(
        frame,
        f"FPS : {fps:.2f}",
        (20, 160),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.65,
        (0, 255, 0),
        2
    )