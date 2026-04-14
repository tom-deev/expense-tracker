import pandas as pd
from storagef.database import get_all_expenses
from coref.expense import Expense


def _to_dataframe(expenses: list[Expense]) -> pd.DataFrame:
    """Convert a list of Expense objects into a pandas DataFrame."""
    if not expenses:
        return pd.DataFrame(columns=["id", "title", "amount", "category", "date", "note"])
    records = [e.to_dict() for e in expenses]
    df = pd.DataFrame(records)
    df["date"] = pd.to_datetime(df["date"])
    df["month"] = df["date"].dt.to_period("M")
    return df


def get_category_summary() -> pd.DataFrame:
    """Return total spending grouped by category."""
    expenses = get_all_expenses()
    df = _to_dataframe(expenses)
    if df.empty:
        return df

    summary = (
        df.groupby("category")["amount"]
        .agg(total="sum", count="count")
        .reset_index()
        .sort_values("total", ascending=False)
    )
    return summary


def get_monthly_summary() -> pd.DataFrame:
    """Return total spending grouped by month."""
    expenses = get_all_expenses()
    df = _to_dataframe(expenses)
    if df.empty:
        return df

    summary = (
        df.groupby("month")["amount"]
        .agg(total="sum", count="count")
        .reset_index()
        .sort_values("month", ascending=False)
    )
    summary["month"] = summary["month"].astype(str)
    return summary


def get_monthly_total(year_month: str) -> float:
    """Return total spending for a specific month (YYYY-MM)."""
    expenses = get_all_expenses()
    df = _to_dataframe(expenses)
    if df.empty:
        return 0.0

    mask = df["date"].dt.to_period("M").astype(str) == year_month
    return float(df.loc[mask, "amount"].sum())


def get_top_expenses(n: int = 5) -> pd.DataFrame:
    """Return the top N most expensive entries."""
    expenses = get_all_expenses()
    df = _to_dataframe(expenses)
    if df.empty:
        return df
    return df.nlargest(n, "amount")[["title", "category", "amount", "date"]]