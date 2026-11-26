# Wind Down: a nighly check-in command-line tool
# Taj Clachar

from datetime import date
from models import Medication, DayEntry
import storage

def main():

    """The actual function"""

    # Provide a dictionary of available medications to choose from
    med_dict = storage.medication_library()

    user_med_choice = (input(f"Hello user!\nPlease choose from the following list of medications:\n{', '.join(med_dict)}\n> ")).strip().lower()
    if user_med_choice not in med_dict:
        print("Please type a medication thats in the provided list")

    # Construct an entry from the users input
    single_entry = DayEntry(date.today(), user_med_choice)
    print(single_entry)

    # Put the different entries into a list (like a library/database of entries)
    entries = []
    entries.append(single_entry)



    

if __name__ == '__main__':
    main()