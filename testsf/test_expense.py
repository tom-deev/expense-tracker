import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import pytest
from pydantic import ValidationError
from coref.expense import Expense


def make_expense(**kwargs):
    defaults = {
        "title": "Coffee",
        "amount": 50.0,
        "category": "Food",
        "date": "2024-06-15",
    }
    defaults.update(kwargs)
    return Expense(**defaults)


# ── Valid expense ────────────────────────────────────────────────────────────

def test_expense_created_successfully():
    expense = make_expense()
    assert expense.title == "Coffee"
    assert expense.amount == 50.0
    assert expense.category == "Food"
    assert expense.date == "2024-06-15"


def test_expense_has_auto_id():
    expense = make_expense()
    assert expense.id is not None
    assert len(expense.id) == 8


def test_expense_default_note_is_empty():
    expense = make_expense()
    assert expense.note == ""


def test_to_dict_returns_all_fields():
    expense = make_expense()
    d = expense.to_dict()
    assert "id" in d
    assert "title" in d
    assert "amount" in d
    assert "category" in d
    assert "date" in d
    assert "note" in d


# ── Amount validation ────────────────────────────────────────────────────────

def test_negative_amount_raises():
    with pytest.raises(ValidationError):
        make_expense(amount=-10.0)


def test_zero_amount_raises():
    with pytest.raises(ValidationError):
        make_expense(amount=0)


def test_amount_is_rounded():
    expense = make_expense(amount=19.999)
    assert expense.amount == 20.0


# ── Title validation ─────────────────────────────────────────────────────────

def test_empty_title_raises():
    with pytest.raises(ValidationError):
        make_expense(title="   ")


# ── Category validation ──────────────────────────────────────────────────────

def test_invalid_category_raises():
    with pytest.raises(ValidationError):
        make_expense(category="Aliens")


def test_valid_categories():
    for cat in ["Food", "Transport", "Shopping", "Health"]:
        expense = make_expense(category=cat)
        assert expense.category == cat


# ── Date validation ──────────────────────────────────────────────────────────

def test_invalid_date_raises():
    with pytest.raises(ValidationError):
        make_expense(date="not-a-date")


def test_valid_date():
    expense = make_expense(date="2023-12-31")
    assert expense.date == "2023-12-31"