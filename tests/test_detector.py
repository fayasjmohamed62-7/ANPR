import cv2
from app.engine.detector import DetectionEngine


def main():

    detector = DetectionEngine()

    frame = cv2.imread(
        "storage/previews/original.jpg"
    )

    if frame is None:
        raise RuntimeError("Test image not found")

    detections = detector.detect(frame)

    for result in detections:

        x1, y1, x2, y2 = result["bbox"]

        confidence = result["confidence"]

        cv2.rectangle(
            frame,
            (x1, y1),
            (x2, y2),
            (0, 255, 0),
            2
        )

        cv2.putText(
            frame,
            f"Marker: {confidence:.2f}",
            (x1, max(15, y1 - 10)),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.5,
            (0, 255, 0),
            2
        )

    cv2.imwrite(
        "storage/previews/detection.jpg",
        frame
    )

    print("Detections:", detections)


if __name__ == "__main__":
    main()