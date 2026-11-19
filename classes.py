# Name: Taj Clachar
# Classes that are contained in this project


class Medication():
    """The blueprint of what a medication should look like"""

    def __init__(self, name, dose, dosage_unit, times_per_day) -> None:
        """Initialize the variables ans and perform cleanup"""


        # Type Checks

        # Ensure user inputs a name after user input is cleaned
        if len(name) <= 0:
            raise ValueError("Medication can't be empty")

        if type(name) != str:
            raise TypeError("Name must be a string!")
        if type(dose) != int and type(dose) != float:
            raise TypeError("Dose must be in integer or a float!")
        if type(dosage_unit) != str:
            raise TypeError("Dosage unit must be a string!")


        # Cleaning
        name = name.strip().lower()
        dosage_unit = dosage_unit.strip().lower()


        self.name = name
        self.dose = dose
        self.dosage_unit = dosage_unit
        self.times_per_day = times_per_day
    

    def __repr__(self) -> str:
        """Class representation"""
        return f"Medication({self.name!r}, {self.dose}, {self.dosage_unit}, {self.times_per_day})"

    def __str__(self) -> str:
        return f"Medication: {self.name}\nDosage: {self.dose} {self.dosage_unit}\nTimes taken per day: {self.times_per_day}"

    # def __add__(self, other):

    #     new_dose = self.dose + other
    #     return Medication('name', new_dose, self.times_per_day)


# class Goal():
#     """The blueprint for what a goal should look like"""

#     def __init__(self, name, category) -> None:
#         self.

# class DayEntry():
#     pass

dexamp5 = Medication( 'H', 5,'mg', 5)
print(dexamp5)