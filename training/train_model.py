
from ultralytics import YOLO
from pathlib import Path
import torch
import shutil

ROOT = Path(__file__).resolve().parents[1]


def train():

    print("PROJECT BLACK - Training Engine")
    print("Initializing YOLO...")

    dataset = ROOT / "datasets/synthetic/data.yaml"

    if not dataset.exists():
        raise FileNotFoundError(dataset)

    device = 0 if torch.cuda.is_available() else "cpu"

    print("CUDA Available:", torch.cuda.is_available())
    print("Training Device:", device)

    model = YOLO("yolo11n.pt")

    print("Starting model training...")

    model.train(
        data=str(dataset),
        epochs=10,
        imgsz=640,
        batch=4,
        device=device,
        workers=0,
        project=str(ROOT / "runs"),
        name="black_detector"
    )

    source = Path(model.trainer.save_dir) / "weights/best.pt"

    destination = ROOT / "weights/test_detector.pt"

    destination.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    if not source.exists():
        raise FileNotFoundError(source)

    shutil.copy2(source, destination)

    print("Training completed successfully!")
    print("Model saved:", destination)


if __name__ == "__main__":
    train()
