from ultralytics import YOLO
from pathlib import Path
import torch


class DetectionEngine:

    def __init__(self):

        weights = Path("weights/test_detector.pt")

        if not weights.exists():
            raise FileNotFoundError("Model not found")

        self.model = YOLO(str(weights))

        self.device = (
            0 if torch.cuda.is_available() else "cpu"
        )

    def detect(self, frame):

        results = self.model.predict(
            source=frame,
            conf=0.5,
            device=self.device,
            verbose=False
        )

        detections = []

        for box in results[0].boxes:

            x1, y1, x2, y2 = map(
                int,
                box.xyxy[0].tolist()
            )

            detections.append({
                "bbox": [x1, y1, x2, y2],
                "confidence": float(box.conf.item()),
                "class_id": int(box.cls.item())
            })

        return detections