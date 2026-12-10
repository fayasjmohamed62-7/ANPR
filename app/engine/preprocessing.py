import cv2


class PreprocessingEngine:

    def resize(self, frame, max_width=960):
        height, width = frame.shape[:2]

        if width <= max_width:
            return frame.copy()

        scale = max_width / width

        return cv2.resize(
            frame,
            (max_width, int(height * scale)),
            interpolation=cv2.INTER_AREA
        )

    def grayscale(self, frame):
        return cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2GRAY
        )

    def denoise(self, frame):
        return cv2.GaussianBlur(
            frame,
            (3, 3),
            0
        )

    def enhance(self, frame):
        clahe = cv2.createCLAHE(
            clipLimit=2.0,
            tileGridSize=(8, 8)
        )

        return clahe.apply(frame)

    def process(self, frame):
        color = self.resize(frame)

        gray = self.grayscale(color)
        denoised = self.denoise(gray)
        enhanced = self.enhance(denoised)

        return color, enhanced