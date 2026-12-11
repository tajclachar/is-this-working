"""test_stats.py - Testing for stats.py"""

from stats import average_level, entries_by_medication, report

# Small fake journal used by several tests: two Vyvanse days, one with
# no medication
EXAMPLE_ENTRY = [
    {"medication": {"medication_name": "Vyvanse"},
     "emotion": {"pleasantness_level": 8, "energy_level": 6}},
    {"medication": {"medication_name": "Vyvanse"},
     "emotion": {"pleasantness_level": 6, "energy_level": 4}},
    {"medication": {"medication_name": None},
     "emotion": {"pleasantness_level": 3, "energy_level": 2}},
]

report_text = report(EXAMPLE_ENTRY)


def test_average_level_empty_list():
    """An empty journal should return None instead of an average"""
    assert average_level([], 'energy_level') is None


def test_average_pleasantness_level():
    """Testing that pleasantness is averaged and rounded properly"""
    assert average_level(EXAMPLE_ENTRY, "pleasantness_level") == 5.67


def test_average_energy_level():
    """Testing that energy is averaged and rounded properly"""
    assert average_level(EXAMPLE_ENTRY, "energy_level") == 4.0


def test_entries_by_medication_groups_correctly():
    """Testing if entries are properly being grouped"""
    groups = entries_by_medication(EXAMPLE_ENTRY)
    assert len(groups["Vyvanse"]) == 2
    assert len(groups[None]) == 1


def test_entries_by_medication_empty_list():
    """An empty list of entries should produce an empty dictionary"""
    assert entries_by_medication([]) == {}


def test_report_empty_journal():
    "A journal that's empty should return the below message denoting absence"
    assert "haven't made any entries" in report([])


def test_report_totals():
    """The report properly shows the totals"""
    assert "Total check-ins: 3" in report_text
    assert "Pleasantness: 5.67" in report_text


def test_report_shows_each_medication():
    """The report properly shows each medication"""
    assert "Vyvanse (2 check-ins)" in report_text
    assert "Pleasantness: 7.0   Energy: 5.0" in report_text


def test_report_includes_no_medication_days():
    """The report properly includes the days where no medication was taken"""
    assert "No medication (1 check-ins)" in report_text
    assert "Pleasantness: 3.0   Energy: 2.0" in report_text
