"""stats.py - Journal entry analysis"""

from storage import load_entries


# Essentially, everything here will use load_entries() and work with that data that is provided
#ex. 
# 
# [
#   {'logged_at': '2026-12-06T14:44:18-05:00', 
#    'medication': {'medication_name': 'Adderall IR', 'dose': 5, 'dosage_unit': 'mg', 'times_per_day': 2}, 
#    'emotion': {'pleasantness_level': 10, 'energy_level': 8, 'quadrant': 'Pleasant, High Energy', 'chosen_feeling': 'loved'}}, 
# 
#   {'logged_at': '2026-12-06T14:44:27-05:00', 
#    'medication': {'medication_name': None, 'dose': None, 'dosage_unit': None, 'times_per_day': None}, 
#    'emotion': {'pleasantness_level': 1, 'energy_level': 5, 'quadrant': 'Unpleasant, Low Energy', 'chosen_feeling': 'lonely'}}
#   ]


def average_level(entries: list, level_name: str) -> float | None:
    """Find the average pleasantness or energy level across the user entire journal
    
    Args:
        entries (list): A list which contains each entry as a dictionary
        level_name (str): the level we are averaging, pleasantness or energy

    Returns:
        float: The average across the entire journal
    
    """

    # Set a the sum to 0 which will add as it parses the list
    sum_of_level = 0

    # The number of entries
    if len(entries) == 0:
        return None
    else: 
        entry_count = len(entries)

    # Index into entry by 'emotion' as the key and then the second key is the level_name
    for entry in entries:
        sum_of_level += entry['emotion'][level_name]
    average_across_journal = round((sum_of_level / entry_count), 2)

    return average_across_journal

def entries_by_medication(entries: list) -> dict:
    """Create a dictionary that groups the entries by medication including None

    Args:
        entries (list): A list of entry dictionaries from load_entries()

    Returns:
        dict: A nested dictionary where the inner key is a medication where each value
        is 
    """

    # Create na empty dictionary
    groups = {}

    # Extract the medication name from the entries
    for entry in entries:
        med_name = entry["medication"]["medication_name"]

        # Check if the medication name is in the dictionary, if not, add it
        if med_name not in groups:
            groups[med_name] = []

        # index into the medication dictionary in the groups dictionary and add the entries
        # that correspond to it
        groups[med_name].append(entry)

    # Return the grouped dictionary
    return groups

def report(entries: list) -> str:
    """A visual report of the findings for the user's journal entry data
    
    Args:
        entries (list): a list of dictionaries which come from load_entries()

    Returns:
        str: An aesthetic version of the findings
    
    """

    # First check if there are even any entries, if there aren't return that there aren't any
    if len(entries) == 0:
        return "You haven't made any entries yet. Once you've made your first entry I will have stats for you!"

    # Provide findings for the top 
    report_list = [
        "===== Wind Down Report =====",
        f"Total check-ins: {len(entries)}",
        "",
        "Overall",
        f"  Pleasantness: {average_level(entries, 'pleasantness_level')}",
        f"  Energy:       {average_level(entries, 'energy_level')}",
        "",
        "By medication",
    ]

    # Get the findings for each medication specifically. 
    for med_name, med_entries in entries_by_medication(entries).items():
        if med_name is None:
            med_name = "No medication"
        pleasantness = average_level(med_entries, "pleasantness_level")
        energy = average_level(med_entries, "energy_level")

        # Add these findings to the "list" above which is the report format
        report_list.append(f"  {med_name} ({len(med_entries)} check-ins)")
        report_list.append(f"    Pleasantness: {pleasantness}   Energy: {energy}")

    final_report = "\n".join(report_list)

    return final_report

if __name__ == "__main__":
    # print(load_entries())
    print(average_level(load_entries(), 'energy_level'))

# Stats.py - A file that holds all of the calculations that will be used to craft a report from the entries


# Questions that I want to answer

# What is my my average energy level

# What is my average pleasantness level?

# Which quadrant did i feel the most

# Which quadrant did i feel the least?

# Which specific emotion did i feel the most? 

# Which specific emotion did a feel the least?

# How many days did a take a specific medication?

# How does a medication correlate with a quadrant of emotion?




# --

# def last_entry(full_entry_list: list) -> None:
#     """Indexes to the most recetnyl added entry, and returns the date to the user"""
#     if len(full_entry_list) <= 0:
#         pass
#     else: 
#         last_entry = full_entry_list[-1]
#         print(f"\nThe most recent entry was... {last_entry}")


# def num_entries(full_entry_list: list) -> int:
#     """Returns the number of entries the user has completed"""

#     pass
