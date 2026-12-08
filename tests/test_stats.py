"""test_stats.py - Testing for stats.py"""

from stats import average_level, entries_by_medication

def test_average_level_empty_list():
    assert average_level([], 'energy_level') is None


def test_entries_by_medication_groups_correctly():
    entries = [
        {"medication": {"medication_name": "Vyvanse"}},
        {"medication": {"medication_name": None}},
        {"medication": {"medication_name": "Vyvanse"}},
    ]
    groups = entries_by_medication(entries)
    assert len(groups["Vyvanse"]) == 2
    assert len(groups[None]) == 1


def test_entries_by_medication_empty_list():
    assert entries_by_medication([]) == {}