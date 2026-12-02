# storage.py
# Copies lists to and from a file.

import json
from datetime import datetime
from models import DayEntry, Medication


JOURNAL = "entries.json"


# Write the file and have it take in a JSON.
# Use the json module and use the dump method (converts dictionary to JSON string)
def medication_library():
    """Return a dictionary of in which the key is the medication name, and the value is 
    the medication object

    Example:
        >>> medication()
        {'adderall ir': Medication( name='Adderall IR', dose=5,dosage_unit='mg', times_per_day=2),
        'vyvanse': Medication( name='Vyvanse', dose=10,dosage_unit='mg', times_per_day=1)}
    
    Args: 
        None
    
    Return: 
        A dictionary where the key is a the medication name (str), and the value is
        the entire medication object (Medication)"""

    adderall_ir_5mg = Medication( name='Adderall IR', dose=5,dosage_unit='mg', times_per_day=2)
    vyvanse_10mg = Medication( name='Vyvanse', dose=10,dosage_unit='mg', times_per_day=1)

    return {adderall_ir_5mg.name.lower():adderall_ir_5mg, vyvanse_10mg.name.lower():vyvanse_10mg}

def med_names(med_dict: dict) -> list:
    """Return a list of medication names from the medication dictionary

    Example:
        >>> dict_ex = {'adderall ir': Medication( name='Adderall IR', dose=5,dosage_unit='mg', times_per_day=2),
                'vyvanse': Medication( name='Vyvanse', dose=10,dosage_unit='mg', times_per_day=1)}
        >>> med_names(dict_ex)
        ['adderall ir', 'vyvanse']

    Args:
        med_dict (dict): Dictionary in which the key is the medication name (lowered) 
        and the value is the Medication object which contains the name without formatting.
    
    Return:
        name_list (list) = A list of uf the unformatted medication names. 
    """

    name_list = []

    for item in med_dict.values():
        med_name = item.name
        name_list.append(med_name)

    return name_list


def entry_to_dict(entry):

    """creating a dictionary for an entry so that it can be converted to a JSON string
    dict: {date: object}"""

    entry_key = entry.logged_at.isoformat(timespec="seconds")
    entry_value = {"medication": entry.entry_med, "dose": entry.dose, "dosage_unit":entry.dosage_unit}

    return {entry_key:entry_value}

def load_entries() -> dict:
    """Loads the entries.json file and if if it doesn't exist, it creates an empty dictionary
    that can used to create the json in save_entries
    
    """
    # First check if a file even exists
    try:
        with open(file=JOURNAL, mode='r') as file:
            data = json.load(file)
    except FileNotFoundError:
        data = {}
    return data

def save_entries(entry_dict):
    """Saves a single entry (in the form of a dictionary) to a json file (entries.json)"""

    # Load the existing dictionary of information
    data = load_entries()

    # Regardless if the file exists or doesn't, update the dictionary with the new entry
    data.update(entry_to_dict(entry_dict))

    # Write the newly update dictionary into the file
    with open(file=JOURNAL, mode='w') as file:
        # Dump converts a dictionary to a JSON string
        json.dump(data, file, indent=2)
        print(f"JSON file '{JOURNAL}' has been updated!")


if __name__ == "__main__":
    # Personal tests
    dexamp5 = Medication( 'H', 5,'mg', 5)
    print(dexamp5)

    testday = DayEntry(datetime.now(), 'Adderall IR')
    print(testday)


    test_entry = entry_to_dict(testday)
    print(test_entry)

    save_entries(testday)

