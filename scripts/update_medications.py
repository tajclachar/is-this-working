"""update_medications.py - Downloads medication names from the RxNorm API"""

from pathlib import Path

import requests

# the URL to the API and the text file name that holds it's data
API_URL = "https://rxnav.nlm.nih.gov/REST/displaynames.json"
MEDICATION_FILE = Path("data/medication_names.txt")


def main():
    """Save every RxNorm display name to MEDICATION_FILE, one per line"""
    response = requests.get(API_URL, timeout=30)
    response.raise_for_status()

    names = response.json()["displayTermsList"]["term"]
    if len(names) == 0:
        raise ValueError("The API returned no names, so nothing was saved")

    MEDICATION_FILE.write_text("\n".join(sorted(names)), encoding="utf-8")
    print(f"Saved {len(names)} medication names to... {MEDICATION_FILE}!")


if __name__ == "__main__":
    main()