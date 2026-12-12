"""test_storage.py - Tests for storage.py"""

from datetime import datetime
import storage
from models import DayEntry, Emotion, Medication
from storage import entry_to_dict, load_entries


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


def test_load_entries_skips_corrupted_line(tmp_path, monkeypatch, capsys):
    """A corrupted line is skipped with a warning while good lines still
    load"""

    # Temporary file path
    journal = tmp_path / "entries.jsonl"

    # Create a fake journal with 3 lines, a valid json, a. corrupted json,
    # and another valid json
    journal.write_text('{"good": 1}\nthis line is garbage\n{"good": 2}\n')

    # Changes the attribute specifically for testing so that the original
    # entries.jsonl is untouched
    monkeypatch.setattr(storage, "JOURNAL", str(journal))

    # Load the entires (list of dictionaries)
    result = load_entries()

    # Check the different lines
    assert len(result) == 2
    assert result[1] == {"good": 2}
    warning = capsys.readouterr().out
    assert "line 2" in warning


def test_load_entries_missing_file_returns_empty_list(tmp_path, monkeypatch):
    """A journal that doesn't exist yet loads as an empty list"""
    monkeypatch.setattr(storage, "JOURNAL", str(tmp_path / "missing.jsonl"))
    assert load_entries() == []
