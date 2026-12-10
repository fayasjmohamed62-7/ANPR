
from ultralytics import YOLO
from collections import Counter
import torch


class VehicleDetectionEngine:

    def __init__(self):

        self.model = YOLO("yolo11n.pt")

        self.device = (
            0 if torch.cuda.is_available()
            else "cpu"
        )

        self.vehicle_classes = [1, 2, 3, 5, 7]

        print("Vehicle Detection Engine Ready")
        print("Device:", self.device)

    def detect(self, frame):

        result = self.model.predict(
            source=frame,
            classes=self.vehicle_classes,
            conf=0.50,
            device=self.device,
            verbose=False
        )[0]

        counts = Counter()

        for box in result.boxes:

            class_id = int(box.cls.item())

            vehicle_type = result.names[class_id]

            counts[vehicle_type] += 1

        return {
            "frame": result.plot(),
            "counts": dict(counts),
            "total": sum(counts.values())
        }
