""" emotions.py - Functions and data related specifically to the emotion Class
 """

# Nested dictionary inspired by Russell's Circumplex Model
EMOTIONS = {
    "Pleasant, High Energy": {
        "ecstatic": "happiness that's hard to contain",
        "optimistic": "excited for what the future holds",
        "loved": "feeling immense care from others"},

    "Unpleasant, High Energy": {
        "annoyed": "slightly peeved",
        "furious": "so angry that you can't focus",
        "frustrated": "feeling as though there an obstacle that you can't"
        " hurdle",
        "stressed": "overwhelm of emotions",
        "nervous": "scared or excited about something"},

    "Unpleasant, Low Energy": {
        "depressed": "feeling helpless",
        "lethargic": "physical tiredness",
        "lonely": "lacking company"},

    "Pleasant, Low Energy": {
        "content": "satisfaction of the present moment",
        "glad": "feeling joy with something particular or with life",
        "pleased": "proud or satisfied about something"}

}


def choose_quadrant(pleasantness_level: int, energy_level: int) -> str:
    """Returns a key that reference the inner dictionary of Emotions that the 
    user will be prompted to see

    >>> choose_quadrant(1,1)
    'Unpleasant, Low Energy'

    >>> choose_quadrant(6,6)
    'Pleasant, High Energy'

    >>> choose_quadrant(1,10)
    'Unpleasant, High Energy'

    >>> choose_quadrant(10,1)
    'Pleasant, Low Energy'

    Args:
        pleasantness_level (int): Integer between 1-10 of pleasant the user is
        feeling energy_level (int): Integer between 1-10 of much energy the 
        user has

    Returns:
        quadrant feeling (str): The quadrant of the russel circumplex model 
        that the user is feeling. These four quadrants are keys. This key will 
        be used to show a user different feels that fall within that quadrant

    """

    # First check the pleasantest level, if energy is also higher, than 6, 
    # returns the key for the happy quadrant,
    # else it returns the key for the relaxed quadrant.
    if pleasantness_level >= 6:
        if energy_level >= 6:
            return "Pleasant, High Energy"
        else:
            return "Pleasant, Low Energy"
        # For the cases where pleasantness is 5 or lower, check to see if 
        # energy level is lower than or equal to 5, if so, return key for sad 
        # quadrant, otherwise, return key for angry quadrant
    else:
        if energy_level <= 5:
            return "Unpleasant, Low Energy"
        else:
            return "Unpleasant, High Energy"
