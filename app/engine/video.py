import cv2
from pathlib import Path


class VideoEngine:

    def __init__(self, source):
        self.source = Path(source)

        if not self.source.is_file():
            raise FileNotFoundError(self.source)

        self.cap = cv2.VideoCapture(str(self.source))

        if not self.cap.isOpened():
            self.cap.release()
            raise RuntimeError("Unable to open video")

    def get_metadata(self):
        return {
            "width": int(self.cap.get(cv2.CAP_PROP_FRAME_WIDTH)),
            "height": int(self.cap.get(cv2.CAP_PROP_FRAME_HEIGHT)),
            "fps": self.cap.get(cv2.CAP_PROP_FPS),
            "total_frames": int(
                self.cap.get(cv2.CAP_PROP_FRAME_COUNT)
            )
        }

    def read_frames(self):
        while True:
            success, frame = self.cap.read()

            if not success:
                break

            yield frame

    def close(self):
        self.cap.release()