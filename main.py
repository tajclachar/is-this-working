# Wind Down: a nighly check-in command-line tool
# Taj Clachar

from datetime import datetime
from models import DayEntry
from storage import save_entries, load_entries
from options import medication_library, med_names, EMOTIONS

def main():

    """The actual function"""

    # Print most recent entry:
    # Collect only the keys from the dictionary by using list()
    all_entries = list(load_entries())
    print(f"HEre are all entries {all_entries}")

    # Reports the most recent Entry date that exists:
    if len(all_entries) <= 0:
        pass
    else: 
        last_entry = all_entries[-1]
        print(f"\nThe most recent entry was... {last_entry}")

    # Load a dictionary of available medications to choose from
    med_dict = medication_library()
    print(f"Here is the Med dict {med_dict}")

    # Create a list of the different medication names
    med_names_list = med_names(med_dict)

    # Prompt user to choose a medication. If the user doesn't pick a medication in the 
    # list, break the loop
    user_med_choice = (input(f"Hello user!\nPlease choose from the following list of medications:\n{", ".join(med_names_list)}\n> ")).strip().lower()
    if user_med_choice not in med_dict:
        print("Please type a medication thats in the provided list")
        return

    # Construct an Entry Object from the users input (the date, and the medication they chose)
    single_entry = DayEntry(datetime.now(), med_dict[user_med_choice], emotion_choice)
    print(single_entry)

    # Save the entries
    save_entries(single_entry)


if __name__ == '__main__':
    # all_entries = list(load_entries())
    # print(all_entries)
    main()