# Stats.py - A file that holds all of the calculations that will be used to craft a report from the entries

def last_entry(full_entry_list: list) -> None:
    """Indexes to the most recetnyl added entry, and returns the date to the user"""
    if len(full_entry_list) <= 0:
        pass
    else: 
        last_entry = full_entry_list[-1]
        print(f"\nThe most recent entry was... {last_entry}")


def num_entries(full_entry_list: list) -> int:
    """Returns the number of entries the user has completed"""