# Wind Down: a nighly check-in command-line tool
# Taj Clachar

from datetime import datetime
from models import DayEntry, Emotion
from storage import save_entries, load_entries
from medication import medication_library, med_names
from prompts import int_in_range, choice_in_dictionary
from emotions import EMOTIONS, choose_quadrant
from stats import report

def main():

    """The actual function"""

    # Collect only the keys from the dictionary by using list()
    # all_entries = list(load_entries())
    # print(f"Here are all entries {all_entries}")

    # Load a dictionary of available medications to choose from
    med_dict = medication_library()

    # Add an option 

    # print(f"Here is the Med dict {med_dict}")

    # Create a list of the different medication names
    med_names_list = med_names(med_dict)

    # Add an option for a medication to not be taken.
    med_dict["none"] = None

    # Prompt user to choose a medication. 
    user_med_choice = choice_in_dictionary(f"Please choose from the following list of medications:\n{", ".join(med_names_list)}, None\n> ", med_dict)

    # User chooses Russel Circumplex Emotion Model Quadrant
    user_pleasantness_level = int_in_range("How pleasant are you feeling on a scale of 1-10? \n> ")
    user_energy_level = int_in_range("How much energy do you have on a scale of 1-10? \n> ")

    # Show the emotions that the user can choose from in the quadrant they fall in
    user_quadrant = choose_quadrant(user_pleasantness_level, user_energy_level)
    user_emotion_choice = choice_in_dictionary(f"Which of these feelings do you resonate most with right now? \n{", ".join(EMOTIONS[user_quadrant])}\n> ", EMOTIONS[user_quadrant])

    # Build the Medication Object
    emotion_object = Emotion(user_pleasantness_level, user_energy_level, user_emotion_choice)

    # Construct an Entry Object from the users input (the date, and the medication they chose)
    single_entry = DayEntry(datetime.now().astimezone(), med_dict[user_med_choice], emotion_object)
    print(f"\n\nHere is your journal entry report! \n{single_entry}")

    # Save the entries
    save_entries(single_entry)

    # Print the report
    print("\n" + report(load_entries()))


if __name__ == '__main__':
    # all_entries = list(load_entries())
    # print(all_entries)
    main()