"""medication.py - Holds the specific functions related to the medication
class"""


# Imports
import json
from models import Medication

MEDICATION_FILE = "data/medications.json"


def medication_library():
    """Return a dictionary of in which the key is the medication name, and the
    value is
    the medication object

    Example:
        >>> medication_library()
        {'adderall ir': Medication('Adderall IR', 5, 'mg', 2),
        'vyvanse': Medication('Vyvanse', 10, 'mg', 1)}

    Args:
        None

    Returns:
        A dictionary where the key is a the medication name (str), and the
        value is the entire medication object (Medication)
        """

    adderall_ir_5mg = Medication(
        name='Adderall IR', dose=5, dosage_unit='mg', times_per_day=2)
    vyvanse_10mg = Medication(name='Vyvanse', dose=10,
                              dosage_unit='mg', times_per_day=1)

    return {adderall_ir_5mg.name.lower(): adderall_ir_5mg,
            vyvanse_10mg.name.lower(): vyvanse_10mg}


def med_names(med_dict: dict) -> list:
    """Return a list of medication names from the medication dictionary

    Example:
        >>> med_names(medication_library())
        ['Adderall IR', 'Vyvanse']

    Args:
        med_dict (dict): Dictionary in which the key is the medication name
        (lowered) and the value is the Medication object which contains the
        name without formatting.

    Returns:
        name_list (list) = A list of uf the unformatted medication names.
    """

    name_list = []

    for item in med_dict.values():
        med_name = item.name
        name_list.append(med_name)

    return name_list


def parse_strength(strength: str) -> tuple[float, str] | None:
    """Split a strength into its dose and unit, or return None if it isn't
    a single simple dose

    Example:
        >>> parse_strength("5 mg 24 HR XR Cap")
        (5.0, 'mg')
        >>> parse_strength("mixed Pack") is None
        True
    """
    parts = strength.split()
    if len(parts) < 2:
        return None

    try:
        dose = float(parts[0])
    except ValueError:
        return None

    unit = parts[1].lower()
    if dose <= 0 or unit not in Medication.ALLOWED_DOSAGE_UNITS:
        return None
    return dose, unit


def load_medications(path: str = MEDICATION_FILE) -> dict:
    """Return each medication name with the strengths our app can handle"""
    with open(path, encoding="utf-8") as file:
        all_medications = json.load(file)

    medications = {}
    for name, strengths in all_medications.items():
        simple = [s for s in strengths if parse_strength(s) is not None]
        if len(simple) > 0:
            medications[name] = simple
    return medications


if __name__ == '__main__':
    # choose_emotion
    pass
