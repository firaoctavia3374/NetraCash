import time

class VoiceManager:
    def __init__(self, cooldown=3):
        self.last_text = ""
        self.last_time = 0
        self.cooldown = cooldown

    def can_speak(self, text):
        current_time = time.time()

        # JIKA NOMINAL BERUBAH (Uang diganti baru)
        if text != self.last_text:
            self.last_text = text
            self.last_time = current_time  # Perbarui waktu
            return True                    # Langsung izinkan bersuara tanpa nunggu cooldown

        # JIKA NOMINAL SAMA (Uang diam di depan kamera, suara akan diulang setiap jeda cooldown)
        if current_time - self.last_time >= self.cooldown:
            self.last_time = current_time
            return True

        return False