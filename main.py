# Wind Down: a nighly check-in command-line tool
# Taj Clachar

from datetime import datetime
from models import Medication, DayEntry
from storage import medication_library, entry_to_dict, save_entries

def main():

    """The actual function"""

    # Provide a dictionary of available medications to choose from
    med_dict = medication_library()

    user_med_choice = (input(f"Hello user!\nPlease choose from the following list of medications:\n{', '.join(med_dict)}\n> ")).strip().lower()
    if user_med_choice not in med_dict:
        print("Please type a medication thats in the provided list")

    # Construct an entry from the users input
    single_entry = DayEntry(datetime.now(), user_med_choice)
    print(single_entry)

    # Put the different entries into a list (like a library/database of entries)

    single_entry_dict_format = entry_to_dict(single_entry)
    save_entries(single_entry_dict_format)


if __name__ == '__main__':
    main()