import json
import os
from config import DATA_FILE_PATH


def ensure_data_file():
    """Create the JSON file with an empty list if it doesn't exist."""
    os.makedirs(os.path.dirname(DATA_FILE_PATH), exist_ok=True)
    if not os.path.exists(DATA_FILE_PATH):
        with open(DATA_FILE_PATH, "w") as f:
            json.dump([], f)


def read_all() -> list[dict]:
    """Load and return all expense records from the JSON file."""
    ensure_data_file()
    with open(DATA_FILE_PATH, "r") as f:
        return json.load(f)


def write_all(expenses: list[dict]):
    """Overwrite the JSON file with the given list of expense dicts."""
    ensure_data_file()
    with open(DATA_FILE_PATH, "w") as f:
        json.dump(expenses, f, indent=2)


def append_one(expense_dict: dict):
    """Add a single expense record to the file."""
    expenses = read_all()
    expenses.append(expense_dict)
    write_all(expenses)