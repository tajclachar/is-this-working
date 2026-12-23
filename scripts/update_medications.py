"""update_medications.py - Downloads medications from the RxTerms API"""

import json
import string
from pathlib import Path

import requests

API_URL = "https://clinicaltables.nlm.nih.gov/api/rxterms/v3/search"
MEDICATION_FILE = Path("data/medications.json")
PAGE_SIZE = 500


def fetch_page(letter: str, offset: int) -> tuple[int, dict]:
    """Return the total matches for a letter and one page of medications"""
    params = {"terms": letter, "ef": "STRENGTHS_AND_FORMS",
              "count": PAGE_SIZE, "offset": offset}
    response = requests.get(API_URL, params=params, timeout=30)
    response.raise_for_status()

    total, names, extra_fields, _ = response.json()
    page = {}
    for name, strengths in zip(names, extra_fields["STRENGTHS_AND_FORMS"]):
        page[name] = [strength.strip() for strength in strengths]
    return total, page


def main():
    """Save every medication and its strengths to MEDICATION_FILE"""
    medications = {}
    for letter in string.ascii_lowercase:
        offset = 0
        total = 1
        while offset < total:
            total, page = fetch_page(letter, offset)
            medications.update(page)
            offset += PAGE_SIZE

    if len(medications) == 0:
        raise ValueError("The API returned nothing, so nothing was saved")

    MEDICATION_FILE.write_text(
        json.dumps(medications, indent=2, sort_keys=True), encoding="utf-8")
    print(f"Saved {len(medications)} medications")


if __name__ == "__main__":
    main()
