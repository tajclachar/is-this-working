"""test_emotions.py - testing for emotions.py"""

from emotions import choose_quadrant, EMOTIONS


# Testing each quadrant
def test_choose_quadrant_pleasant_high():
    "Test for the 'Pleasant, High Energy' quadrant's boundaries"
    assert choose_quadrant(6, 6) == "Pleasant, High Energy"


def test_choose_quadrant_pleasant_low():
    "Test for the 'Pleasant, Low Energy' quadrant's boundaries"
    assert choose_quadrant(6, 5) == "Pleasant, Low Energy"


def test_choose_quadrant_unpleasant_low():
    "Test for the 'Unpleasant, Low Energy' quadrant's boundaries"
    assert choose_quadrant(5, 5) == "Unpleasant, Low Energy"


def test_choose_quadrant_unpleasant_high():
    "Test for the 'Unpleasant, High Energy' quadrant's boundaries"
    assert choose_quadrant(5, 6) == "Unpleasant, High Energy"


def test_key_in_emotions_dictionary():
    """Ensure that each quadrant works as a key for the EMOTIONS dictionary"""
    for pleasant_level in range(1, 11):
        for energy_level in range(1, 11):
            assert choose_quadrant(pleasant_level, energy_level) in EMOTIONS


def test_feeling_words_are_lowercase():
    """Test that keys are lower case to match user inputs that will be
    lowercase"""
    for feelings in EMOTIONS.values():
        for word in feelings:
            assert word == word.lower()


def test_every_feeling_has_a_definition():
    """Test that each of the definitions in the Emotions dictionary (words)
    has a definition"""
    for feelings in EMOTIONS.values():
        for definition in feelings.values():
            assert definition.strip() != ""
