"""test_medication.py - Tests for medication.py"""

from medication import med_names, medication_library, parse_strength


def test_medication__library_keys_are_lowercase():
    """Testing if function properly contains lowered version of the keys
    so that they match the user's input"""
    key_list = ["adderall ir", "vyvanse"]
    assert list(medication_library().keys()) == key_list


def test_med_names_keep_capitalization():
    """Testing if function lists the keys in their original form"""
    med_name_list = ["Adderall IR", "Vyvanse"]
    assert med_names(medication_library()) == med_name_list


def test_parse_strength_splits_dose_and_unit():
    """Test that a simple strength becomes a number and a unit"""
    assert parse_strength("5 mg 24 HR XR Cap") == (5.0, "mg")


def test_parse_strength_rejects_complex_strengths():
    """Test that mixtures, liquids and packs return None"""
    for strength in ["5-325 mg Tab", "10 mg/ml Sol", "mixed Pack", ""]:
        assert parse_strength(strength) is None
