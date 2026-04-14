from utilsf.constants import CATEGORIES


def get_all_categories() -> list[str]:
    """Return the full list of supported categories."""
    return CATEGORIES


def is_valid_category(category: str) -> bool:
    """Check if a given category is in the supported list."""
    return category in CATEGORIES


def display_categories() -> str:
    """Return a numbered string of all categories (for CLI prompts)."""
    lines = [f"  {i + 1}. {cat}" for i, cat in enumerate(CATEGORIES)]
    return "\n".join(lines)