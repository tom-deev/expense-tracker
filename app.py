import sys
import os

# Make sure all subpackages are importable from project root
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from rich.console import Console
from interfacef.menu import show_main_menu, get_menu_choice, is_valid_choice
from interfacef.cli import (
    prompt_add_expense,
    show_all_expenses,
    prompt_delete_expense,
    show_category_summary,
    show_monthly_analysis,
    show_budget_status,
    show_top_expenses,
)

console = Console()


def run():
    """Main loop — show menu and handle user choice."""
    while True:
        console.clear()
        show_main_menu()

        choice = get_menu_choice()

        if not is_valid_choice(choice):
            console.print("[red]\n  Invalid option. Try again.[/red]")
            console.input("\n  Press Enter to continue...")
            continue

        console.print()

        if choice == "1":
            prompt_add_expense()
        elif choice == "2":
            show_all_expenses()
        elif choice == "3":
            prompt_delete_expense()
        elif choice == "4":
            show_category_summary()
        elif choice == "5":
            show_monthly_analysis()
        elif choice == "6":
            show_budget_status()
        elif choice == "7":
            show_top_expenses()
        elif choice == "0":
            console.print("[bold cyan]  Goodbye! 👋[/bold cyan]\n")
            break

        console.input("\n  [dim]Press Enter to continue...[/dim]")


if __name__ == "__main__":
    run()