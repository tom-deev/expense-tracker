from datetime import date
from utilsf.constants import DATE_FORMAT


def get_today() -> str:
    """Return today's date as a YYYY-MM-DD string."""
    return date.today().strftime(DATE_FORMAT)


def get_current_month() -> str:
    """Return current month as YYYY-MM string."""
    return date.today().strftime("%Y-%m")


def format_currency(amount: float) -> str:
    """Format a float as a currency string."""
    return f"₹{amount:,.2f}"


def truncate(text: str, max_len: int = 30) -> str:
    """Truncate long strings for display in tables."""
    return text if len(text) <= max_len else text[:max_len - 3] + "..."