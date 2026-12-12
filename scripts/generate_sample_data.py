"""generate_sample_data.py - Creates a fake journal for demos and analysis.

Every fake entry is built with the real Medication, Emotion, and DayEntry
classes, so it passes the exact same validation as a real check-in.
"""

import json
import random
from datetime import datetime, timedelta
from pathlib import Path

from emotions import EMOTIONS, choose_quadrant
from medication import medication_library
from models import DayEntry, Emotion
from storage import entry_to_dict

SAMPLE_FILE = Path("data/sample_entries.jsonl")
DAYS = 365

# How much each option shifts the average mood (pleasantness, energy), so
# the analysis has a real pattern to find. None means no medication.
MOOD_SHIFT = {"adderall ir": (1, 2), "vyvanse": (-1, 1), None: (0, 0)}


def clamp(level: int) -> int:
    """Keep a level inside the 1-10 scale"""
    return max(1, min(10, level))


def main():
    """Write DAYS fake nightly check-ins to SAMPLE_FILE"""
    random.seed(5001)  # same "random" data every run, so results repeat
    meds = medication_library()
    start = datetime(2025, 12, 1, 21, 0).astimezone()

    SAMPLE_FILE.parent.mkdir(exist_ok=True)
    with open(SAMPLE_FILE, mode="w") as file:
        for day in range(DAYS):
            med_key = random.choice(list(MOOD_SHIFT))
            pleasant_shift, energy_shift = MOOD_SHIFT[med_key]
            pleasantness = clamp(round(random.gauss(6, 2)) + pleasant_shift)
            energy = clamp(round(random.gauss(5, 2)) + energy_shift)
            quadrant = choose_quadrant(pleasantness, energy)
            feeling = random.choice(list(EMOTIONS[quadrant]))

            entry = DayEntry(start + timedelta(days=day),
                             meds[med_key] if med_key else None,
                             Emotion(pleasantness, energy, feeling))
            file.write(json.dumps(entry_to_dict(entry)) + "\n")

    print(f"Wrote {DAYS} fake entries to {SAMPLE_FILE}")


if __name__ == "__main__":
    main()
