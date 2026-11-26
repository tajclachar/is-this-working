# storage.py
# Copies lists to and from a file.

import json
from datetime import date
from models import DayEntry

JOURNAL = "entries.json"


def save_entries(entry):
    
    data = []
    # Make a dictionary out of the passed in DayEntry object so that it can be passed into a JSON

    dict_entry = dict()

    data.append(dict_entry)

    with open(file=JOURNAL, mode='w') as file:
        json.dump(l)

# def load_entries():
#     with open(JOURNAL, 'w') as file
#     # info = 
#     pass