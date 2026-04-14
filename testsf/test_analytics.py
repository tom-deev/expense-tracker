import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import pytest
from unittest.mock import patch
from coref.expense import Expense
from servicesf.analytics_service import (
    get_category_summary,
    get_monthly_summary,
    get_monthly_total,
    get_top_expenses,
)

SAMPLE_EXPENSES = [
    Expense(title="Lunch",  amount=150.0, category="Food",          date="2024-06-10"),
    Expense(title="Bus",    amount=30.0,  category="Transport",     date="2024-06-11"),
    Expense(title="Dinner", amount=200.0, category="Food",          date="2024-06-15"),
    Expense(title="Movie",  amount=300.0, category="Entertainment", date="2024-07-01"),
    Expense(title="Gym",    amount=500.0, category="Health",        date="2024-07-05"),
]


@patch("servicesf.analytics_service.get_all_expenses", return_value=SAMPLE_EXPENSES)
def test_category_summary_has_correct_totals(mock_db):
    df = get_category_summary()
    food_row = df[df["category"] == "Food"].iloc[0]
    assert food_row["total"] == 350.0
    assert food_row["count"] == 2


@patch("servicesf.analytics_service.get_all_expenses", return_value=SAMPLE_EXPENSES)
def test_category_summary_sorted_descending(mock_db):
    df = get_category_summary()
    totals = list(df["total"])
    assert totals == sorted(totals, reverse=True)


@patch("servicesf.analytics_service.get_all_expenses", return_value=SAMPLE_EXPENSES)
def test_monthly_summary_groups_correctly(mock_db):
    df = get_monthly_summary()
    assert len(df) == 2  # June and July


@patch("servicesf.analytics_service.get_all_expenses", return_value=SAMPLE_EXPENSES)
def test_monthly_total_for_june(mock_db):
    total = get_monthly_total("2024-06")
    assert total == 380.0


@patch("servicesf.analytics_service.get_all_expenses", return_value=SAMPLE_EXPENSES)
def test_monthly_total_for_missing_month(mock_db):
    total = get_monthly_total("2020-01")
    assert total == 0.0


@patch("servicesf.analytics_service.get_all_expenses", return_value=SAMPLE_EXPENSES)
def test_top_expenses_returns_n_items(mock_db):
    df = get_top_expenses(3)
    assert len(df) == 3


@patch("servicesf.analytics_service.get_all_expenses", return_value=SAMPLE_EXPENSES)
def test_top_expenses_sorted_by_amount(mock_db):
    df = get_top_expenses(5)
    amounts = list(df["amount"])
    assert amounts == sorted(amounts, reverse=True)


@patch("servicesf.analytics_service.get_all_expenses", return_value=[])
def test_empty_data_returns_empty_df(mock_db):
    df = get_category_summary()
    assert df.empty