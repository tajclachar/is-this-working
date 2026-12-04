# storage.py
# Copies lists to and from a file.

import json
from datetime import datetime
from models import DayEntry, Medication, Emotion
from emotions import choose_quadrant


JOURNAL = "entries.json"


# Write the file and have it take in a JSON.
# Use the json module and use the dump method (converts dictionary to JSON string)

def entry_to_dict(entry: DayEntry) -> dict:
    """Return a a nested dictionary in which the key is the moment the entry was logged while 
    the value is the object
    
    Example:
        

    Args:
        entry (DayEntry): A a singular "journal entry" object

    Return:
        A dictionary in which the key is the logged_at attribute of the entry object
        and the value are the different components of the entry.
    """

    # Use istofrmat() since JSON's can't store datetime objects
    entry_key = entry.logged_at.isoformat(timespec="seconds")

    # Convert medication object into a dictionary since JSONs can store dictionaries but
    # they can't store my raw Medication object.
    entry_value =  {"medication": 
                        {"medication_name": entry.med_object.name, 
                        "dose": entry.med_object.dose, 
                        "dosage_unit":entry.med_object.dosage_unit, 
                        "times_per_day": entry.med_object.times_per_day},

                    "emotion":
                        {"pleasantness_level": entry.emotion_object.pleasantness_level,
                         "energy_level": entry.emotion_object.energy_level,
                         "quadrant": choose_quadrant(entry.emotion_object.pleasantness_level, entry.emotion_object.energy_level),
                         "chosen_feeling": entry.emotion_object.chosen_feeling}
                     }

    # Return the dictionary
    return {entry_key:entry_value}


def load_entries() -> dict:
    """Return every saved entry from a JSON file. If the file doesn't exist, the file
    creates an empty dictionary. 

    Args:
        None: 

    Return:
        A nested dictionary where the objet itself is a dictionary that contains key value pairs which come from entry_to_dict.
        This means that each of the nested dictionaries has the same structure which is the date
        as the key and the object converted to a dictionary as the value
    """
    # Check if the file exists, if so, load it (make the entire json fil a dictionary.), otherwise
    try:
        with open(file=JOURNAL, mode='r') as file:
            data = json.load(file)
    except FileNotFoundError:
        data = {}
    return data


def save_entries(entry_dict):
    """Saves a single entry (in the form of a dictionary) to a json file (entries.json)
    
    Args:
        entry_dict (dict): A singular DayEntry object that is in the form of a dictionary. This comes from entry_to_dict which converts a DayEntry object to a dictionary
        
    Return:
        None. The function writes an entry (dict) to the json dictionary thus, updating 
        the json dict, and then writing the json dict to a json file. A print message is 
        displayed denoting that the json file was updated.
    """

    # Load the existing dictionary of information
    data = load_entries()

    # Regardless if the file exists or doesn't, update the dictionary with the new entry
    data.update(entry_to_dict(entry_dict))

    # Write the newly update dictionary into the file
    with open(file=JOURNAL, mode='w') as file:
        # Dump converts a dictionary to a JSON string
        json.dump(data, file, indent=2)
        print(f"\n\nJSON file '{JOURNAL}' has been updated!")


if __name__ == "__main__":
    # Personal tests
    dexamp5 = Medication( 'H', 5,'mg', 5)
    print(dexamp5)

    ex_emotion = Emotion(2,6,'annoyed')

    testday = DayEntry(datetime.now(), dexamp5, ex_emotion)
    print(testday)


    test_entry = entry_to_dict(testday)
    print(test_entry)

    save_entries(testday)

