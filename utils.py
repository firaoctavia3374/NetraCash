LABELS = {
    "1000": "Rp1.000",
    "2000": "Rp2.000",
    "5000": "Rp5.000",
    "10000": "Rp10.000",
    "20000": "Rp20.000",
    "50000": "Rp50.000",
    "100000": "Rp100.000",
}

VOICE_TEXT = {
    "Rp1.000": "Seribu rupiah",
    "Rp2.000": "Dua ribu rupiah",
    "Rp5.000": "Lima ribu rupiah",
    "Rp10.000": "Sepuluh ribu rupiah",
    "Rp20.000": "Dua puluh ribu rupiah",
    "Rp50.000": "Lima puluh ribu rupiah",
    "Rp100.000": "Seratus ribu rupiah",
}

def format_label(label):
    return LABELS.get(str(label), label)

def get_voice(label):
    return VOICE_TEXT.get(label, label)