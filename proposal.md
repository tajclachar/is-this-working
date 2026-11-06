# Medication Log - Taj Clachar Project Proposal 
Create a Python command-line tool that can replace the daily medication log that I currently keep in my notes app. I type info into this everyday but its not clean and if i ever wanted to find information in it, things are misspelled, and its super sloppy. It also could help answer to see timeline of effects and how things are panning out.

---

## Features

1. Log a Dose. Will have the ability to add old date so it won't be based off of a "now" date/time. Picked from the medications with optional note section
2. Add a note optionally tied to a med stored int he timeline as doses. Sometimes I had important notes about effects and stuff throughout the day
3. Make it possible to add, remove, or edit meds.
4. Saves and loads to CSV

### Stretch (If time permits)
1. Show time since last dose
2. Daily streak if taking medication
3. Removing an entry

---

## Structures
1. `Medication` (Class)
- Would contain, Name, Dose, Times Per Day. Using a class so that the shape can always stay the same since the class is the blueprint
- Using __init__ will validate the data ex. dose can't be less than 0.
2. `meds` (Dictionary)
- A dictionary that will hold the name of the medication as the key and the object as its value. By doing so we can do things like grab the dose, the time per day, dn the name. This also will allow us to grab the medication by name
- i often type medicaitons in wrong so having this will allow checking if a Medication object is in the meds dictionary. More validation.
3. `LogEntry` (Class)
- Would contain Medication name (optional), the date/time it was taken, and an optional note
4. `logs` (list)
- A list of all of the entries that will be saved to and loaded from a CSV
- Order matters. Doses and Notes live on one timeline and the order is important especially for notes being added. 
5. `days_taken` (set)
- A set which is unique can easily display all of the days medication was taken without containing duplicates. 

---



## Reports
1. Did I take {mediation_name} today?
2. Have I missed a dose?

---

## File Breakdown
1. models.py: Stores classes, Medication and LogEntry
2. storage.py: a file that reads and writes the CSV
3. reports.py: last taken, missed doses
4. main.py: A menu similar to the one in color_tools

---


## Error Handling
1. Typing a med thats not in the 
2. If the CSV doesn't exist, th function shouldn't crash, it should create one.

---

## Timeline (5 Week Plan)

11/6-8
- Create files with docstrings and requirements

11/9-15 
- models.py
- Have Classes created and finalized

11/16-22
- storage.py
- Ensure that logs list works and can be loaded from and saved to a CSV

11/23-29
- main.py
- Create the "menu" where we can choose to add or remove meds, add a note
- Ensure errors can be handled like meds that don't have objects created for them

11/30-12/6
- reports.py
- Use the data and information we hvae created to now draw insights and conclusions like an analyst

12/7-10
- Ensure there aren't any bugs lingering over and create a polished Readme.
- Ensure formatting is PEP8 ready

---

## Testing Plan
- Test using doctest
- Use a sample CSV for testing, could AI generate this possibly.
