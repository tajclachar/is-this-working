"""models.py - Holds each of the different classes"""
from datetime import datetime
from emotions import EMOTIONS, choose_quadrant


class Medication():
    """The blueprint of what a medication should look like"""

    ALLOWED_DOSAGE_UNITS = {"mg", "ml", "mcg", "g"}

    def __init__(self, name, dose, dosage_unit, times_per_day) -> None:
        """Initializes, cleans and handles attribute errors in instantiating
        an object"""

        # Type Checks
        if type(name) is not str:
            raise TypeError("Name must be a string!")
        if type(dose) is not int and type(dose) is not float:
            raise TypeError("Dose must be in integer or a float!")
        if type(dosage_unit) is not str:
            raise TypeError("Dosage unit must be a string!")
        if type(times_per_day) is not int:
            raise TypeError("Times per day must be an integer!")

        # Cleaning
        name = name.strip()
        dosage_unit = dosage_unit.strip().lower()

        # Value checks
        if len(name) <= 0:
            raise ValueError("Medication can't be empty")
        if dose <= 0:
            raise ValueError("Dose must be greater than 0")
        if dosage_unit not in self.ALLOWED_DOSAGE_UNITS:
            raise ValueError(
                "Incorrect dosage unit inputted, please choose from the "
                f"following: {self.ALLOWED_DOSAGE_UNITS}")
        if times_per_day < 1:
            raise ValueError("The TPD (Times per Day) must be at least 1")

        self.name = name
        self.dose = dose
        self.dosage_unit = dosage_unit
        self.times_per_day = times_per_day

    def __repr__(self) -> str:
        """Returns a developer-facing version of the medication."""
        return (
            f"Medication({self.name!r}, "
            f"{self.dose!r}, {self.dosage_unit!r}, "
            f"{self.times_per_day!r})")

    def __str__(self) -> str:
        """Returns a readable summary of the medication."""
        return (
            f"Medication: {self.name}\nDosage: "
            f"{self.dose} {self.dosage_unit}\nTimes taken per day:"
            f"{self.times_per_day}")


class Emotion:
    """The blueprint for how an emotion should look"""

    def __init__(self, pleasantness_level: int, energy_level: int,
                 chosen_feeling: str) -> None:
        """Type checks, value checks and initialization"""
        # Type Checks
        if not isinstance(pleasantness_level, int):
            raise TypeError("Pleasantness level must be an integer.")
        if not isinstance(energy_level, int):
            raise TypeError("Energy level must be an integer.")
        if not isinstance(chosen_feeling, str):
            raise TypeError("Chosen feeling must be a string.")

        # Value Check
        if pleasantness_level > 10 or pleasantness_level < 1:
            raise ValueError("Please only input a value 1-10")
        if energy_level > 10 or energy_level < 1:
            raise ValueError("Please only input a value 1-10")
        if chosen_feeling not in EMOTIONS[choose_quadrant(pleasantness_level,
                                                          energy_level)]:
            raise ValueError("Please choose a feeling thats from the list")

        # Initialize
        self.pleasantness_level = pleasantness_level
        self.energy_level = energy_level
        self.chosen_feeling = chosen_feeling

    def __repr__(self) -> str:
        """Returns a developer-facing version of Emotion"""
        return (
            f"Emotion({self.pleasantness_level!r}, {self.energy_level!r}, "
            f"{self.chosen_feeling!r})")

    def __str__(self) -> str:
        """Returns a readable summary of the Emotion."""
        return (f"Pleasantness Level (1-10): {self.pleasantness_level}\n"
                f"Energy Level (1-10): {self.energy_level}\n"
                f"Feeling... {(self.chosen_feeling).capitalize()}"
                )


class DayEntry:
    """ The blueprint for what an entry should look like. Essentially
    just groups the different options together and adds the date"""

    def __init__(self, logged_at, med_object, emotion_object) -> None:
        """Error handles and initializes variables"""
        # Type Check
        if type(logged_at) is not datetime:
            raise TypeError(
                "Date inputted in the wrong format. Should be of type date.")
        if med_object is not None and not isinstance(med_object,
                                                     Medication):
            raise TypeError("Medication entered in the wrong format. "
                            "Should be of type Medication or None")

        # Initializing
        self.logged_at = logged_at
        self.med_object = med_object
        self.emotion_object = emotion_object

    def __repr__(self) -> str:
        """Returns a developer-facing version of the Entry"""
        return (f"DayEntry({self.logged_at!r}, "
                f"{self.med_object!r}, {self.emotion_object!r})")

    def __str__(self) -> str:
        """Returns a readable summary of the Entry."""
        if self.med_object is None:
            return (f"\nDate: {self.logged_at}\n"
                    f"You felt...\n{self.emotion_object}")
        else:
            return (f"You took...\n{self.med_object}\n"
                    f"Date: {self.logged_at}\n"
                    f"You felt...\n{self.emotion_object}")


if __name__ == "__main__":
    # Personal tests
    dexamp5 = Medication('H', 5, 'mg', 5)
    print(dexamp5)

    ex_emotion = Emotion(2, 6,
                         'annoyed')

    testday = DayEntry(datetime.now().astimezone(),
                       dexamp5, ex_emotion)
    print(testday)
