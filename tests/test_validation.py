from app.services.validation import ValidationEngine


validator = ValidationEngine()


def test_valid_identifier():
    assert validator.validate("TEST1234", 0.98)


def test_invalid_identifier():
    assert not validator.validate("HELLO", 0.99)


def test_low_confidence():
    assert not validator.validate("TEST1234", 0.40)


def test_normalization():
    assert validator.normalize("test 1234") == "TEST1234"