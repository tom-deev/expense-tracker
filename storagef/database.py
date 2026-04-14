from storagef.file_handler import read_all, write_all, append_one
from coref.expense import Expense


def get_all_expenses() -> list[Expense]:
    """Return all stored expenses as Expense objects."""
    raw_list = read_all()
    return [Expense(**item) for item in raw_list]


def save_expense(expense: Expense):
    """Persist a new expense to storage."""
    append_one(expense.to_dict())


def delete_expense_by_id(expense_id: str) -> bool:
    """
    Remove an expense by its ID.
    Returns True if something was deleted, False if ID wasn't found.
    """
    all_expenses = read_all()
    filtered = [e for e in all_expenses if e["id"] != expense_id]

    if len(filtered) == len(all_expenses):
        return False  # nothing removed

    write_all(filtered)
    return True


def find_expense_by_id(expense_id: str) -> Expense | None:
    """Find and return a single expense by ID, or None."""
    for expense in get_all_expenses():
        if expense.id == expense_id:
            return expense
    return None