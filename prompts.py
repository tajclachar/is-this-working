"""prompts.py - functions that take an input from the user and also handle
errors."""


def int_in_range(prompt: str, lower_bound: int = 1,
                 upper_bound: int = 10) -> int:
    """Return a integer value between and including the upper lower bounds of
    an input

        Args:
        prompt (str): a string asking the user a question
        lower_bound (int): an lower bounds for the range
        upper_bound (int) the upper bounds for the range

    Returns:
        int: returns an integer
    """

    # Using a while True loop so that the user is prompted until they
    # correctly input.
    while True:
        user_number_input = (input(prompt)).strip()
        total_bounds = range(lower_bound, upper_bound + 1)

        # Check if the string input from the user can be converted to an int,
        # if not,
        # prompt the user again.
        try:
            clean_integer_input = int(user_number_input)
        except ValueError:
            print(f"{user_number_input} must be an integer! Try again")
            continue

        # If the the cleaned_integer isn't within the range, inform the user
        # of the error
        if clean_integer_input not in total_bounds:
            print(
                f"Please only input a number that is from {lower_bound} - "
                f"{upper_bound}")
        else:
            return clean_integer_input


def choice_in_dictionary(prompt: str, options: dict) -> str:
    """Returns an a clean version of the users option

    Args:
        prompt (str): a string asking the user a question
        options (dict): a dictionary containing different options for the user
          to choose from

    Returns:
        str: the user's pick
        """

    while True:
        raw_user_input = (input(prompt)).strip().lower()
        if raw_user_input not in options:
            print("Please select an options from the selection of choices")
        else:
            return raw_user_input


if __name__ == "__main__":
