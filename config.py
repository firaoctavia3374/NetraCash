"""
NetraCash Configuration
"""

# ======================
# MODEL & DATA
# ======================
MODEL_PATH = "models/best.pt"

# ======================
# CAMERA
# ======================
CAMERA_INDEX = 0
FRAME_WIDTH = 1280
FRAME_HEIGHT = 720

# ======================
# DETECTION
# ======================
CONFIDENCE_THRESHOLD = 0.75
STABILITY_FRAMES = 2  # Jumlah frame berturut-turut agar dianggap STABLE

# ======================
# TTS (Voice)
# ======================
ENABLE_VOICE = True
VOICE_COOLDOWN = 1  # Jeda dalam detik untuk pengulangan suara nominal yang sama

# ======================
# UI DISPLAY
# ======================
WINDOW_NAME = "NetraCash AI"
BOX_COLOR = (0, 255, 0)
TEXT_COLOR = (255, 255, 255)
PANEL_COLOR = (40, 40, 40)