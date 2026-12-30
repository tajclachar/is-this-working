"""test_analysis.py - Tests for analysis.py"""

from analysis import (entries_to_df, last_days, mood_by_medication,
                      mood_by_month, rank_by_medication)


def make_entry(logged_at, medication, pleasantness, feeling):
    """Build one journal entry so each test doesn't have to repeat it"""
    return {"logged_at": logged_at,
            "medication": {"medication_name": medication},
            "emotion": {"pleasantness_level": pleasantness,
                        "energy_level": 5, "quadrant": "test",
                        "chosen_feeling": feeling}}


ENTRIES = [
    make_entry("2026-01-31T21:00:00-05:00", "Vyvanse", 4, "glad"),
    make_entry("2026-02-01T21:00:00-05:00", "Vyvanse", 8, "glad"),
    make_entry("2026-02-02T21:00:00.123456-05:00", "Vyvanse", 6, "content"),
    make_entry("2026-02-03T21:00:00-05:00", None, 2, "lonely")]


def test_late_night_entry_stays_in_its_month():
    """Test that 9 PM on Jan 31 counts as January, not February"""
    result = mood_by_month(entries_to_df(ENTRIES))
    assert list(result["month"]) == ["2026-01", "2026-02"]
    assert list(result["check_ins"]) == [1, 3]


def test_mood_by_medication_averages():
    """Test averages, and that no medication gets its own row"""
    result = mood_by_medication(entries_to_df(ENTRIES))
    assert result.loc["Vyvanse", "avg_pleasantness"] == 6
    assert result.loc["No medication", "check_ins"] == 1


def test_last_days_leaves_out_the_cutoff_day():
    """Test that the last 2 days returns 2 check-ins, not 3"""
    assert len(last_days(entries_to_df(ENTRIES), 2)) == 2


def test_rank_by_medication_puts_top_feeling_first():
    """Test that the most common feeling is first for a medication"""
    result = rank_by_medication(entries_to_df(ENTRIES), "feeling")
    vyvanse = result[result["medication"] == "Vyvanse"]
    assert list(vyvanse["feeling"]) == ["glad", "content"]
    assert list(vyvanse["count"]) == [2, 1]
