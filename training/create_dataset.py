import cv2
import random
import numpy as np
from pathlib import Path

random.seed(42)

ROOT = Path("datasets/synthetic").resolve()

for split, count in [("train", 100), ("val", 25)]:

    images = ROOT / "images" / split
    labels = ROOT / "labels" / split

    images.mkdir(parents=True, exist_ok=True)
    labels.mkdir(parents=True, exist_ok=True)

    for i in range(count):

        frame = np.full(
            (480, 640, 3),
            random.randint(40, 100),
            dtype=np.uint8
        )

        x = random.randint(30, 300)
        y = random.randint(30, 320)

        w = 300
        h = 90

        cv2.rectangle(
            frame,
            (x, y),
            (x + w, y + h),
            (230, 230, 230),
            -1
        )

        cv2.putText(
            frame,
            f"TEST{i:04d}",
            (x + 15, y + 60),
            cv2.FONT_HERSHEY_SIMPLEX,
            1.4,
            (0, 0, 0),
            3
        )

        cv2.imwrite(
            str(images / f"{i}.jpg"),
            frame
        )

        xc = (x + w / 2) / 640
        yc = (y + h / 2) / 480

        label = f"0 {xc} {yc} {w/640} {h/480}"

        (labels / f"{i}.txt").write_text(label)

yaml = f"""
path: "{ROOT.as_posix()}"
train: images/train
val: images/val
names:
  0: test_marker
"""

(ROOT / "data.yaml").write_text(yaml)

print("Synthetic dataset created successfully")