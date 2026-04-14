from servicesf.analytics_service import (
    get_category_summary,
    get_monthly_summary,
    get_monthly_total,
    get_top_expenses,
)
from utilsf.helpers import format_currency, get_current_month
from config import BUDGET_LIMIT


def build_category_report() -> list[dict]:
    """
    Build a list of dicts with category, total, count
    ready to display in a table.
    """
    df = get_category_summary()
    if df.empty:
        return []

    rows = []
    for _, row in df.iterrows():
        rows.append({
            "category": row["category"],
            "total": format_currency(row["total"]),
            "count": int(row["count"]),
        })
    return rows


def build_monthly_report() -> list[dict]:
    """Build a list of dicts with month, total, count."""
    df = get_monthly_summary()
    if df.empty:
        return []

    rows = []
    for _, row in df.iterrows():
        rows.append({
            "month": row["month"],
            "total": format_currency(row["total"]),
            "count": int(row["count"]),
        })
    return rows


def build_top_expenses_report(n: int = 5) -> list[dict]:
    """Build a list of the top N expenses."""
    df = get_top_expenses(n)
    if df.empty:
        return []

    rows = []
    for _, row in df.iterrows():
        rows.append({
            "title": row["title"],
            "category": row["category"],
            "amount": format_currency(row["amount"]),
            "date": str(row["date"].date()),
        })
    return rows


def check_budget_warning(year_month: str = None) -> tuple[bool, float, float]:
    """
    Check if spending has crossed the budget limit for a given month.
    Returns (is_over_budget, current_total, budget_limit).
    """
    if year_month is None:
        year_month = get_current_month()

    total = get_monthly_total(year_month)
    is_over = total >= BUDGET_LIMIT
    return is_over, total, BUDGET_LIMIT