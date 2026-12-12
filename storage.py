"""storage.py - contains the functions for converting, saving, and loading
 entries"""

import json
from datetime import datetime
from models import DayEntry, Medication, Emotion
from emotions import choose_quadrant


JOURNAL = "entries.jsonl"


def entry_to_dict(entry: DayEntry) -> dict:
    """Return a a nested dictionary in which the key is the moment the entry
    was logged while the value is the object

    Example:


    Args:
        entry (DayEntry): A a singular "journal entry" object

    Returns:
        A dictionary which has 3 keys, in which each value is a dictionary
        logged_at (when the entry was logged), medication (the a dictionary
        containing the medication object), emotion (a dictionary  containing
        the information in the emotion object )
    """

    # Convert medication object into a dictionary since JSONs can store
    # dictionaries but they can't store my raw Medication object.

    # Assign none values if the user decides not to log a medication.
    if entry.med_object is None:
        medication_info = {
            "medication_name": None,
            "dose": None,
            "dosage_unit": None,
            "times_per_day": None}
    else:
        medication_info = {
            "medication_name": entry.med_object.name,
            "dose": entry.med_object.dose,
            "dosage_unit": entry.med_object.dosage_unit,
            "times_per_day": entry.med_object.times_per_day}

    emotion_info = {
        "pleasantness_level": entry.emotion_object.pleasantness_level,
        "energy_level": entry.emotion_object.energy_level,
        "quadrant": choose_quadrant(entry.emotion_object.pleasantness_level,
                                    entry.emotion_object.energy_level),
        "chosen_feeling": entry.emotion_object.chosen_feeling}

    # Final formatted entry
    formatted_entry = {
        "logged_at": entry.logged_at.isoformat(timespec="seconds"),
        "medication": medication_info,
        "emotion": emotion_info}

    # Return the dictionary
    return formatted_entry


def load_entries(path: str | None = None) -> list:
    """Return every saved entry from a JSON Lines file as a list. If the file
    doesn't exist, an empty list is returned. In addition, corrupted lines are
    skipped with a warning.

    Args:
        path: a files path
        None

    Returns:
        A list of dictionaries where each dictionary is a saved entry to the
        journal. Dictionaries come from entry_to_dict.
    """

    # Allows for a path to be passed in but if one isn't, it defaults to
    # JOURNAL which is entries.jsonl
    if path is None:
        path = JOURNAL

    # create an empty list for the json list
    entry_list = []

    # Check if the file exists, if so, load it (make the entire json fil a
    # dictionary.), otherwise
    try:
        with open(file=path, mode='r') as file:
            for line_number, line in enumerate(file, start=1):
                # Ignore blank lines. Convert each line in the json to a
                # dictionary and append it to the list
                if not line.strip():
                    continue

                try:
                    single_entry = json.loads(line)
                except json.JSONDecodeError:
                    print(f"Warning: skipped corrupted entry on line "
                          f"{line_number} of {path}")
                    continue
                entry_list.append(single_entry)
    except FileNotFoundError:
        pass

    return entry_list


def save_entries(entry):
    """Saves a single entry (in the form of a dictionary) to a json file
    (entries.json)

    Args:
        entry_dict (Entry): A singular DayEntry object

    Returns:
        None. The function writes an entry (dict) to the json dictionary thus,
          updating
        the json dict, and then writing the json dict to a json file. A print
        message is  displayed denoting that the json file was updated.
    """

    # Convert the entry object into a dictionary
    new_entry = entry_to_dict(entry)

    # Append the new entry to the file
    with open(file=JOURNAL, mode='a') as file:
        # Dump converts a dictionary to a JSON string
        file.write(json.dumps(new_entry) + "\n")

    print(f"\n\nJSON file '{JOURNAL}' has been updated!")


if __name__ == "__main__":
    # Personal tests
    dexamp5 = Medication('H', 5, 'mg', 5)
    print(dexamp5)
    ex_emotion = Emotion(2, 6, 'annoyed')
    testday = DayEntry(datetime.now().astimezone(), dexamp5, ex_emotion)
    print(testday)

    test_entry = entry_to_dict(testday)
    print(test_entry)
