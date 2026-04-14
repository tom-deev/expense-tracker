from rich.console import Console
from rich.panel import Panel
from rich.text import Text
from utilsf.constants import APP_NAME, APP_VERSION

console = Console()

MENU_OPTIONS = {
    "1": "Add Expense",
    "2": "View All Expenses",
    "3": "Delete Expense",
    "4": "Category Summary",
    "5": "Monthly Analysis",
    "6": "Budget Status",
    "7": "Top 5 Expenses",
    "0": "Exit",
}


def show_main_menu():
    """Print the main menu panel."""
    text = Text()
    text.append(f"\n  {APP_NAME} ", style="bold cyan")
    text.append(f"v{APP_VERSION}\n\n", style="dim")

    for key, label in MENU_OPTIONS.items():
        if key == "0":
            text.append(f"  [{key}] ", style="bold red")
        else:
            text.append(f"  [{key}] ", style="bold yellow")
        text.append(f"{label}\n", style="white")

    console.print(Panel(text, border_style="cyan", padding=(0, 2)))


def get_menu_choice() -> str:
    """Ask user to pick a menu option and return the raw input."""
    choice = console.input("\n[bold cyan]  → Choose an option: [/bold cyan]").strip()
    return choice


def is_valid_choice(choice: str) -> bool:
    return choice in MENU_OPTIONS