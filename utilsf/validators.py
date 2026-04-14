from coref.category import get_all_categories


def validate_amount_input(raw: str) -> tuple[bool, float | None, str]:
    """
    Try to parse the user's amount input.
    Returns (is_valid, parsed_float, error_message).
    """
    try:
        amount = float(raw.strip())
        if amount <= 0:
            return False, None, "Amount must be greater than zero."
        return True, amount, ""
    except ValueError:
        return False, None, "Please enter a valid number."


def validate_category_choice(raw: str) -> tuple[bool, str, str]:
    """
    Validate a category picked by number or name.
    Returns (is_valid, category_name, error_message).
    """
    categories = get_all_categories()

    # User typed a number
    if raw.strip().isdigit():
        index = int(raw.strip()) - 1
        if 0 <= index < len(categories):
            return True, categories[index], ""
        return False, "", f"Pick a number between 1 and {len(categories)}."

    # User typed a name
    match = raw.strip().capitalize()
    if match in categories:
        return True, match, ""

    return False, "", f"'{raw}' is not a valid category."


def validate_date_input(raw: str) -> tuple[bool, str, str]:
    """
    Validate a date string in YYYY-MM-DD format.
    Returns (is_valid, date_string, error_message).
    """
    from datetime import date
    raw = raw.strip()
    try:
        date.fromisoformat(raw)
        return True, raw, ""
    except ValueError:
        return False, "", "Date must be in YYYY-MM-DD format (e.g. 2024-06-15)."