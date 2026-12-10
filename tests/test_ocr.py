import cv2
import numpy as np
import json
import time

from app.engine.ocr import OCREngine
from app.services.validation import ValidationEngine


def main():

    image = np.full(
        (100, 320, 3),
        255,
        dtype=np.uint8
    )

    cv2.putText(
        image,
        "TEST1234",
        (20, 65),
        cv2.FONT_HERSHEY_SIMPLEX,
        1.5,
        (0, 0, 0),
        3
    )

    ocr = OCREngine()
    validator = ValidationEngine()

    start = time.perf_counter()

    result = ocr.recognize(image)

    if result is None:
        print("No text recognized")
        return

    result["valid"] = validator.validate(
        result["text"],
        result["confidence"]
    )

    result["latency_ms"] = round(
        (time.perf_counter() - start) * 1000,
        2
    )

    print(json.dumps(result, indent=4))


if __name__ == "__main__":
    main()