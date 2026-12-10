import cv2
import numpy as np
from pathlib import Path

root = Path(__file__).resolve().parents[1]
output = root / "storage" / "test_video.avi"

output.parent.mkdir(parents=True, exist_ok=True)

writer = cv2.VideoWriter(
    str(output),
    cv2.VideoWriter_fourcc(*"MJPG"),
    30,
    (640, 480)
)

if not writer.isOpened():
    raise RuntimeError("Video writer failed")

for i in range(150):

    frame = np.full(
        (480, 640, 3),
        70,
        dtype=np.uint8
    )

    cv2.rectangle(
        frame,
        (160, 180),
        (480, 280),
        (230, 230, 230),
        -1
    )

    cv2.putText(
        frame,
        "TEST1234",
        (185, 245),
        cv2.FONT_HERSHEY_SIMPLEX,
        1.5,
        (0, 0, 0),
        3
    )

    writer.write(frame)

writer.release()

print("Test video created:", output)