from app.services.deduplication import DeduplicationEngine
from app.services.validation import ValidationEngine


def test_duplicate_detection():

    engine = DeduplicationEngine()

    assert not engine.is_duplicate("TEST1234")

    engine.register("TEST1234")

    assert engine.is_duplicate("TEST1234")


def test_clear_duplicates():

    engine = DeduplicationEngine()

    engine.register("TEST1234")
    engine.clear()

    assert not engine.is_duplicate("TEST1234")


def test_validation():

    validator = ValidationEngine()

    assert validator.validate("TEST1234", 0.95)


def test_invalid_identifier():

    validator = ValidationEngine()

    assert not validator.validate("INVALID", 0.95)