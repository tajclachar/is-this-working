# Prompts.py - Functions that take an input from the user and also handle errors.

def int_in_range(prompt, lower_bound=1, upper_bound=10):
    """Return a integer value between and including the upper lower bounds of an input
    
    Examples:
        >>> int_in_range("Hi Hello")
    A"""

    # Using a while True loop to that the user is prompted until they correctly input.
    while True:
        user_number_input = (input(prompt)).strip()
        total_bounds = range(lower_bound, upper_bound + 1)

        # Check if the string input from the user can be converted to an int, if not,
        # prompt the user again.
        try:
            clean_integer_input = int(user_number_input)
        except ValueError:
            print(f"{user_number_input} must be an integer! Try again")
            continue

        # If the the cleaned_integer isn't within the range, inform the user of the error
        if clean_integer_input not in total_bounds:
            raise ValueError(f"Please only input a number that is from {lower_bound} - {upper_bound}")
        else:
            return clean_integer_input

def choice_in_dictionary(prompt: str, options: dict) -> str:
    """Returns an a clean version of the users option
    
    Args: 
        prompt (str): a string asking the user a question
        options (dict): a dictionary containing different options for the user to choose from

    Returns:
        str: the user's pick
        """

    while True:
        raw_user_input = (input(prompt)).strip()
        if raw_user_input not in options.keys():
            raise ValueError("Please select an options from the selection of choices")
        else:
            return raw_user_input
        

if __name__ == "__main__":
    ex_dict = {}
    test_p = ""