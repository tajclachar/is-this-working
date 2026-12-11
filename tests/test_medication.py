"""test_medication.py - Tests for medication.py"""

from medication import med_names, medication_library


def test_medication__library_keys_are_lowercase():
    """Testing if function properly contains lowered version of the keys
    so that they match the user's input"""
    key_list = ["adderall ir", "vyvanse"]
    assert list(medication_library().keys()) == key_list


def test_med_names_keep_capitalization():
    """Testing if function lists the keys in their original form"""
    med_name_list = ["Adderall IR", "Vyvanse"]
    assert med_names(medication_library()) == med_name_list
