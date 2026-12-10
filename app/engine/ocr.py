from paddleocr import TextRecognition


class OCREngine:

    def __init__(self):

        print("Initializing OCR Engine...")

        self.model = TextRecognition(
            model_name="PP-OCRv5_mobile_rec",
            device="cpu",
            enable_mkldnn=False
        )

        print("OCR Engine initialized")

    def recognize(self, image):

        if image is None or image.size == 0:
            return None

        results = self.model.predict(
            input=image,
            batch_size=1
        )

        for result in results:

            data = result.json["res"]

            return {
                "text": data["rec_text"],
                "confidence": float(data["rec_score"])
            }

        return None