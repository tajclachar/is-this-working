# options.py a file that holds the different things a user can pick. All of the different 
# options in a chest


# Imports
from models import Medication


# Nested dictionary inspired by Russell's Circumplex Model
EMOTIONS = {
    "Pleasant, High Energy": {
        "ecstatic": "happiness thats hard to contain",
        "optimistic":"excited for what the future holds",
        "loved":"feeling immense care from others"},

    "Unpleasant, High Energy": {
        "annoyed": "slightly peeved",
        "furious":"so angry that you can't focus",
        "frustrated":"seeling as though there an obstacle that you can't hurdle",
        "stressed":"overwhelm of emotions",
        "nervous":"scared or excited about something"},

    "Unpleasant, Low Energy": {
        "depressed":"feeling helpless",
        "lethargic":"physical tiredness",
        "lonely":"lacking company"},

    "Pleasant, Low Energy": {
        "content":"satisfaction of the present moment",
        "glad":"feeling joy with something particular or with life",
        "pleased":"proud or satisfied about something"}

}


def choose_quadrant(pleasantness_level: int, energy_level: int) -> str:
    """Returns a key that reference the inner dictionary of Emotions that the user will 
    be prompted to see

    >>> choose_quadrant(1,1)
    'Unpleasant, Low Energy'

    >>> choose_quadrant(6,6)
    'Pleasant, High Energy'

    >>> choose_quadrant(1,10)
    'Unpleasant, High Energy'

    >>> choose_quadrant(10,1)
    'Pleasant, Low Energy'
    
    Args:
        pleasantness_level (int): Integer between 1-10 of pleasant the user is feeling
        energy_level (int): Integer between 1-10 of much energy the user has

    Return:
        quadrant feeling (str): The quadrant of the russel circumplex model that the 
        user is feeling. These four quadrants are keys. This key will be used to show a
        user different feels that fall within that quadrant

    """

    # First check the pleasantest level, if energy is also higher, than 6, returns the key for the happy quadrant,
    # else it returns the key for the relaxed quadrant.
    if pleasantness_level >= 6:
        if energy_level >= 6:
            return "Pleasant, High Energy"
        else:
            return "Pleasant Low Energy"
        # For the cases where pleasantness is 5 or lower, check to see if energy level is lower than or equal to 5,
        # if so, return key for sad quadrant, otherwise, return key for angry quadrant
    else: 
        if energy_level <= 5:
            return "Unpleasant, Low Energy"
        else:
            return "Unpleasant, High Energy"

def choose_emotion(emotion_quadrant: str):
    """Returns options from dictionary"""

    print(EMOTIONS[emotion_quadrant])

    chosen_emotion = input("Which if the emotions are you feeling?").strip()

    try:
        if chosen_emotion


def medication_library():
    """Return a dictionary of in which the key is the medication name, and the value is 
    the medication object

    Example:
        >>> medication_library()
        {'adderall ir': Medication('Adderall IR', 5, 'mg', 2), 'vyvanse': Medication('Vyvanse', 10, 'mg', 1)}
    
    Args: 
        None
    
    Return: 
        A dictionary where the key is a the medication name (str), and the value is
        the entire medication object (Medication)
        """

    adderall_ir_5mg = Medication( name='Adderall IR', dose=5,dosage_unit='mg', times_per_day=2)
    vyvanse_10mg = Medication( name='Vyvanse', dose=10,dosage_unit='mg', times_per_day=1)

    return {adderall_ir_5mg.name.lower():adderall_ir_5mg, vyvanse_10mg.name.lower():vyvanse_10mg}


def med_names(med_dict: dict) -> list:
    """Return a list of medication names from the medication dictionary

    Example:
        >>> med_names(medication_library())
        ['Adderall IR', 'Vyvanse']

    Args:
        med_dict (dict): Dictionary in which the key is the medication name (lowered) 
        and the value is the Medication object which contains the name without formatting.
    
    Return:
        name_list (list) = A list of uf the unformatted medication names. 
    """

    name_list = []

    for item in med_dict.values():
        med_name = item.name
        name_list.append(med_name)

    return name_list


if __name__ == '__main__':
    # choose_emotion