
import time
import logging

from app.database import Base, engine
from app.engine.video import VideoEngine
from app.engine.preprocessing import PreprocessingEngine
from app.engine.detector import DetectionEngine
from app.engine.ocr import OCREngine
from app.services.validation import ValidationEngine
from app.services.deduplication import DeduplicationEngine
from app.services.storage import StorageEngine


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)


def run_pipeline():

    print("PROJECT BLACK - Integrated Test Pipeline")

    Base.metadata.create_all(bind=engine)

    processor = PreprocessingEngine()
    detector = DetectionEngine()
    ocr = OCREngine()
    validator = ValidationEngine()
    deduplicator = DeduplicationEngine()
    storage = StorageEngine()

    video = VideoEngine("storage/test_video.avi")

    frames = 0
    detections_count = 0
    saved_events = 0
    duplicates = 0

    start = time.perf_counter()

    try:

        for frame in video.read_frames():

            frames += 1

            color, enhanced = processor.process(frame)

            detections = detector.detect(color)

            for detection in detections:

                detections_count += 1

                x1, y1, x2, y2 = detection["bbox"]

                height, width = color.shape[:2]

                x1 = max(0, x1)
                y1 = max(0, y1)
                x2 = min(width, x2)
                y2 = min(height, y2)

                crop = color[y1:y2, x1:x2]

                if crop.size == 0:
                    continue

                result = ocr.recognize(crop)

                if result is None:
                    continue

                identifier = validator.normalize(
                    result["text"]
                )

                confidence = min(
                    detection["confidence"],
                    result["confidence"]
                )

                if not validator.validate(
                    identifier, confidence
                ):
                    continue

                if deduplicator.is_duplicate(identifier):

                    duplicates += 1
                    continue

                event_id = storage.save_event(
                    identifier,
                    confidence
                )

                deduplicator.register(identifier)

                saved_events += 1

                logging.info(
                    "Test event saved: %s | ID: %s",
                    identifier,
                    event_id
                )

    finally:

        video.close()

    elapsed = time.perf_counter() - start

    print("\n--- PIPELINE REPORT ---")

    print("Frames processed:", frames)
    print("Objects detected:", detections_count)
    print("Events saved:", saved_events)
    print("Duplicates skipped:", duplicates)
    print("Processing time:", round(elapsed, 2))

    if elapsed > 0:
        print("Pipeline FPS:", round(frames / elapsed, 2))


if __name__ == "__main__":
    run_pipeline()
