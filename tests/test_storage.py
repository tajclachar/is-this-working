"""test_storage.py - Tests for storage.py"""

from datetime import datetime
from models import DayEntry, Emotion, Medication
from storage import entry_to_dict


TESTING_DATE = datetime(2026, 9, 7, 9, 30)


def test_entry_to_dict_with_medication():
    """Test that an entry that contains medication is properly converted to a
    dictionary"""
    entry = DayEntry(TESTING_DATE, Medication(
        "Adderall IR", 5, "mg", 1), Emotion(10, 10, "ecstatic"))
    result = entry_to_dict(entry)
    assert result["logged_at"] == "2026-09-07T09:30:00"
    assert result["medication"]["medication_name"] == "Adderall IR"
    assert result["medication"]["dose"] == 5


def test_entry_to_dict_without_medication():
    """No medication is saved as the same keys filled with None."""
    entry = DayEntry(TESTING_DATE, None, Emotion(10, 10, "ecstatic"))
    result = entry_to_dict(entry)
    assert result["medication"]["medication_name"] is None
    assert result["medication"]["dose"] is None


def test_entry_to_dict_emotion():
    """Check that the emotion dictionary includes both the quadrant and the
    chosen feeling"""
    entry = DayEntry(TESTING_DATE, None, Emotion(10, 10, "ecstatic"))
    result = entry_to_dict(entry)
    assert result["emotion"]["quadrant"] == "Pleasant, High Energy"
    assert result["emotion"]["chosen_feeling"] == "ecstatic"
