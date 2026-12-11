""" test_models.py - testing for the classes, Medication, Emotion,
and DayEntry"""

from datetime import datetime
import pytest
from models import Medication, Emotion, DayEntry
from emotions import EMOTIONS, choose_quadrant

# Samples to use for testing
TESTING_DATE = datetime(2026, 12, 1, 9, 30)


def make_emotion():
    """Return a valid Emotion for building DayEntry objects."""
    return Emotion(10, 10, "ecstatic")


def make_medication():
    """Return a valid Medication for building DayEntry objects."""
    return Medication("Adderall IR", 5, "mg", 1)

# --
# Medication Tests
# --


def test_medication_attributes():
    """Test that a valid medication object stores each of its attributes
    properly"""
    med = Medication("Vyvanse", 10, "mg", 1)
    assert med.name == "Vyvanse"
    assert med.dose == 10
    assert med.dosage_unit == "mg"
    assert med.times_per_day == 1


def test_medication_float_dose():
    """Check if a float dose is accepted"""
    med = Medication("Vyvanse", 2.5, "mg", 1)
    assert med.dose == 2.5


def test_medication_name_strip_and_capitalization():
    """Check if extra space and capitalization is kept"""
    med = Medication("      Adderall IR", 5, "mg", 2)
    assert med.name == "Adderall IR"


def test_medication_dose_not_a_number():
    """A dose of thats not a number raises a ValueError"""
    with pytest.raises(TypeError):
        Medication("Vyvanse", "10", "mg", 1)


def test_medication_dose_of_zero():
    """A dose of 0 raises a ValueError"""
    with pytest.raises(ValueError):
        Medication("Vyvanse", 0, "mg", 1)


def test_medication_unit_not_available():
    """Testing a dosage unit thats not in the allowed list"""
    with pytest.raises(ValueError):
        Medication("Vyvanse", 10, "lbs", 1)


def test_medication_taken_zero_times_per_day():
    """Taking a medication 0 times per day raises a ValueError"""
    with pytest.raises(ValueError):
        Medication("Adderall IR", 5, "mg", 0)

# --
# Emotion Tests
# --


def test_emotion_attributes():
    """Test if a valid Emotion object properly stores its attributes"""
    emotion = Emotion(10, 10, "ecstatic")
    assert emotion.pleasantness_level == 10
    assert emotion.energy_level == 10
    assert emotion.chosen_feeling == "ecstatic"


def test_emotion_pleasantness_level_too_low():
    """A pleasantness score below 1 is invalid"""
    with pytest.raises(ValueError):
        Emotion(0, 10, "ecstatic")


def test_emotion_pleasantness_level_too_high():
    """A pleasantness score above 10 is invalid"""
    with pytest.raises(ValueError):
        Emotion(11, 10, "nervous")


def test_emotion_energy_level_too_high():
    """An energy score above 10 is invalid"""
    with pytest.raises(ValueError):
        Emotion(10, 11, "ecstatic")


def test_emotion_energy_level_too_low():
    """An energy score below 1 is invalid"""
    with pytest.raises(ValueError):
        Emotion(10, 0, "nervous")


def test_emotion_feeling_from_wrong_quadrant():
    """Chosen feelings must be selected from the quadrant they fall in"""
    with pytest.raises(ValueError):
        Emotion(1, 1, "ecstatic")


def test_emotion_feeling_does_not_exist():
    """Chosen feeling must actually be in the list of provided words"""
    with pytest.raises(ValueError):
        Emotion(10, 10, "superb")


def test_pleasantness_type():
    """Pleasantness being given a string should raise a TypeError"""
    with pytest.raises(TypeError):
        Emotion('10', 10, "ecstatic")

# --
# DayEntry Tests
# --


def test_day_entry_with_medication():
    """Check if a DayEntry object properly stores its attributes"""
    med = make_medication()
    entry = DayEntry(TESTING_DATE, med, make_emotion())
    assert entry.logged_at == TESTING_DATE
    assert entry.med_object is med


def test_day_entry_no_medication():
    """Entries can take no medication, None"""
    entry = DayEntry(TESTING_DATE, None, make_emotion())
    assert entry.med_object is None


def test_day_entry_medication_object_type():
    """A string is nto a valid input for medication"""
    with pytest.raises(TypeError):
        DayEntry(TESTING_DATE, "Vyvanse", make_emotion())


def test_day_entry_str_without_medication():
    """If the entry doesn't have a medication, its not included in the
    print statement"""
    entry = DayEntry(TESTING_DATE, None, make_emotion())
    assert "Medication:" not in str(entry)
