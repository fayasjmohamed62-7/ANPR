
import cv2
import time

from pathlib import Path
from app.engine.vehicle_detector import (
    VehicleDetectionEngine
)


def main():

    source = Path("storage/videos/traffic.mp4")

    if not source.is_file():
        raise FileNotFoundError(source)

    detector = VehicleDetectionEngine()

    cap = cv2.VideoCapture(str(source))

    if not cap.isOpened():
        cap.release()
        raise RuntimeError("Unable to open video")

    frames = 0
    start = time.perf_counter()

    try:

        while True:

            success, frame = cap.read()

            if not success:
                break

            result = detector.detect(frame)

            frames += 1

            display = result["frame"]

            cv2.putText(
                display,
                f"Vehicles: {result['total']}",
                (20, 35),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 255, 0),
                2
            )

            cv2.imshow(
                "PROJECT BLACK - Vehicle Detection",
                display
            )

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

    finally:

        cap.release()
        cv2.destroyAllWindows()

    elapsed = time.perf_counter() - start

    print("Frames processed:", frames)

    if elapsed > 0:
        print("Average FPS:", round(frames / elapsed, 2))


if __name__ == "__main__":
    main()
