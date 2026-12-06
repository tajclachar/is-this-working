"""test_emotions.py - pytests for emotions.py"""

import pytest
from emotions import choose_quadrant

def test_choose_quadrant_high_pleasant():
    assert choose_quadrant(10,6) == "Pleasant, High Energy"
