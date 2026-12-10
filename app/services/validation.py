import re


class ValidationEngine:

    def normalize(self, text):

        text = text.upper().strip()

        return re.sub(r"\s+", "", text)

    def validate(self, text, confidence):

        text = self.normalize(text)

        if confidence < 0.80:
            return False

        pattern = r"^TEST[0-9]{4}$"

        return bool(re.fullmatch(pattern, text))