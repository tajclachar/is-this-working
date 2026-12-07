"""test_stats.py - Testing for stats.py"""

from stats import average_level

def test_average_level_empty_list():
    assert average_level([], 'energy_level') is None