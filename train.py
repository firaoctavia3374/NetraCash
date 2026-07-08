from ultralytics import YOLO


def main():
    print("=" * 50)
    print("NetraCash - Training Model YOLO11")
    print("=" * 50)

    # Memuat model pre-trained YOLO11 Nano
    model = YOLO("yolo11n.pt")

    # Training model
    results = model.train(
        data="dataset/data.yaml",
        epochs=50,
        imgsz=640,
        batch=8,
        workers=2,
        patience=20,
        device="cpu",      # gunakan 0 jika memiliki GPU NVIDIA
        project="models",
        name="NetraCash"
    )

    print("\nTraining selesai!")
    print("Model terbaik tersimpan di folder models/NetraCash/weights/")


if __name__ == "__main__":
    main()