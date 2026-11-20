# Wind Down: a nighly check-in command-line tool
# Taj Clachar

from datetime import date
from models import Medication, DayEntry
import storage


# def add_dose():
#     """Provide the user an option to add a dose"""
#     pass # Harding coding the available medications for now.


def main():

    """The actual function"""
    adderall_ir_5mg = Medication( name='Adderall IR', dose=5,dosage_unit='mg', times_per_day=2)
    vyvanse_10mg = Medication( name='Vyvanse', dose=10,dosage_unit='mg', times_per_day=1)

    med_dict = {adderall_ir_5mg.name:adderall_ir_5mg, vyvanse_10mg.name:vyvanse_10mg}
    # print(med_dict)


    # print(f"Hello user!\nPlease choose from the following list of medications:\n{med_dict.items()}")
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