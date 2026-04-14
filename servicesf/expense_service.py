from coref.expense import Expense
from storagef.database import (
    get_all_expenses,
    save_expense,
    delete_expense_by_id,
    find_expense_by_id,
)


def add_expense(title: str, amount: float, category: str, date: str, note: str = "") -> Expense:
    """Validate and save a new expense. Returns the created Expense."""
    expense = Expense(
        title=title,
        amount=amount,
        category=category,
        date=date,
        note=note,
    )
    save_expense(expense)
    return expense


def get_expenses() -> list[Expense]:
    """Return all expenses sorted by date (newest first)."""
    expenses = get_all_expenses()
    return sorted(expenses, key=lambda e: e.date, reverse=True)


def delete_expense(expense_id: str) -> bool:
    """Delete an expense by ID. Returns True on success."""
    return delete_expense_by_id(expense_id)


def get_expense(expense_id: str) -> Expense | None:
    """Fetch a single expense by its ID."""
    return find_expense_by_id(expense_id)


def get_expenses_by_category(category: str) -> list[Expense]:
    """Filter expenses by a specific category."""
    return [e for e in get_all_expenses() if e.category == category]


def get_expenses_by_month(year_month: str) -> list[Expense]:
    """
    Return expenses for a given month.
    year_month should be in 'YYYY-MM' format.
    """
    return [e for e in get_all_expenses() if e.date.startswith(year_month)]