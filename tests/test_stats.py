"""test_stats.py - Testing for stats.py"""

from stats import average_level, entries_by_medication, report

# Small fake journal used by several tests: two Vyvanse days, one with no medication
EXAMPLE_ENTRY = [
    {"medication": {"medication_name": "Vyvanse"},
     "emotion": {"pleasantness_level": 8, "energy_level": 6}},
    {"medication": {"medication_name": "Vyvanse"},
     "emotion": {"pleasantness_level": 6, "energy_level": 4}},
    {"medication": {"medication_name": None},
     "emotion": {"pleasantness_level": 3, "energy_level": 2}},
]

def test_average_level_empty_list():
    assert average_level([], 'energy_level') is None


def test_average_pleasantness_level():
    assert average_level(EXAMPLE_ENTRY, "pleasantness_level") == 5.67


def test_average_energy_level():
    assert average_level(EXAMPLE_ENTRY, "energy_level") == 4.0


def test_entries_by_medication_groups_correctly():
    groups = entries_by_medication(EXAMPLE_ENTRY)
    assert len(groups["Vyvanse"]) == 2
    assert len(groups[None]) == 1


def test_entries_by_medication_empty_list():
    assert entries_by_medication([]) == {}