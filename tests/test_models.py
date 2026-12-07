""" test_models.py - testing for the classes, Medication, Emotion, and DayEntry"""

from datetime import datetime
import pytest
from models import Medication, Emotion
from emotions import EMOTIONS, choose_quadrant

TESTING_DATE = datetime(2026, 12,1,9, 30)


# --
# Medication Tests
# --
def test_medication_attributes():
    med = Medication("Vyvanse", 10, "mg", 1)
    assert med.name == "Vyvanse"
    assert med.dose == 10
    assert med.dosage_unit == "mg"
    assert med.times_per_day == 1

def test_medication_float_dose():
    med = Medication("Vyvanse", 2.5, "mg", 1)
    assert med.dose == 2.5

def test_medication_name_strip_and_capitalization():
    med = Medication("      Adderall IR", 5, "mg", 2)
    assert med.name == "Adderall IR"

def test_medication_dose_not_a_number():
    with pytest.raises(TypeError):
        Medication("Vyvanse", "10", "mg", 1)

def test_medication_dose_of_zero():
    with pytest.raises(ValueError):
        Medication("Vyvanse", 0, "mg", 1)

def test_medication_unit_not_available():
    with pytest.raises(ValueError):
        Medication("Vyvanse", 10, "lbs", 1)

def test_medication_taken_zero_times_per_day():
    with pytest.raises(ValueError):
        Medication("Adderall IR", 5, "mg", 0)

# --
# Emotion Tests
# --
def test_emotion_attributes():
    emotion = Emotion(10, 10, "ecstatic")
    assert emotion.pleasantness_level == 10
    assert emotion.energy_level == 10
    assert emotion.chosen_feeling == "ecstatic"

def test_emotion_pleasantness_level_too_low():
    with pytest.raises(ValueError):
        Emotion(0, 10, "ecstatic")

def test_emotion_pleasantness_level_too_high():
    with pytest.raises(ValueError):
        Emotion(11, 10, "nervous")

def test_emotion_energy_level_too_high():
    with pytest.raises(ValueError):
        Emotion(10, 11, "ecstatic")

def test_emotion_energy_level_too_low():
    with pytest.raises(ValueError):
        Emotion(10, 0, "nervous")

def test_emotion_feeling_from_wrong_quadrant():
    with pytest.raises(ValueError):
        Emotion(1, 1, "ecstatic")

def test_emotion_feeling_does_not_exist():
    with pytest.raises(ValueError):
        Emotion(10, 10, "superb")

def test_pleasantness_type():
    with pytest.raises(TypeError):
        Emotion('10', 10, "ecstatic")

