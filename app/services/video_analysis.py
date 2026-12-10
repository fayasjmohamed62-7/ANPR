
import cv2
import time

from collections import Counter
from functools import lru_cache

from app.engine.vehicle_detector import (
    VehicleDetectionEngine
)


@lru_cache(maxsize=1)
def get_detector():
    return VehicleDetectionEngine()


def analyze_video(source):

    cap = cv2.VideoCapture(str(source))

    if not cap.isOpened():
        cap.release()
        raise ValueError("Unable to open video")

    counts = Counter()

    frames = 0
    peak_vehicles = 0
    max_frames = 120

    start = time.perf_counter()

    try:

        detector = get_detector()

        while frames < max_frames:

            success, frame = cap.read()

            if not success:
                break

            result = detector.detect(frame)

            counts.update(result["counts"])

            peak_vehicles = max(
                peak_vehicles,
                result["total"]
            )

            frames += 1

    finally:

        cap.release()

    elapsed = time.perf_counter() - start

    if frames == 0:
        raise ValueError("No readable video frames")

    return {
        "status": "success",
        "frames_processed": frames,
        "peak_vehicles_per_frame": peak_vehicles,
        "detections_by_type": dict(counts),
        "processing_time": round(elapsed, 2),
        "processing_fps": round(
            frames / max(elapsed, 0.001), 2
        ),
        "frame_limit": max_frames
    }
