from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich import box

from servicesf.expense_service import (
    add_expense,
    get_expenses,
    delete_expense,
)
from servicesf.report_service import (
    build_category_report,
    build_monthly_report,
    build_top_expenses_report,
    check_budget_warning,
)
from coref.category import display_categories
from utilsf.validators import (
    validate_amount_input,
    validate_category_choice,
    validate_date_input,
)
from utilsf.helpers import format_currency, get_today, get_current_month

console = Console()


# ─── Add Expense ────────────────────────────────────────────────────────────

def prompt_add_expense():
    console.print(Panel("[bold green]Add New Expense[/bold green]", border_style="green"))

    title = console.input("[cyan]  Title: [/cyan]").strip()
    if not title:
        console.print("[red]  Title cannot be empty.[/red]")
        return

    # Amount
    while True:
        raw = console.input("[cyan]  Amount (₹): [/cyan]")
        ok, amount, err = validate_amount_input(raw)
        if ok:
            break
        console.print(f"[red]  {err}[/red]")

    # Category
    console.print(f"\n[cyan]  Categories:[/cyan]\n{display_categories()}\n")
    while True:
        raw = console.input("[cyan]  Category (name or number): [/cyan]")
        ok, category, err = validate_category_choice(raw)
        if ok:
            break
        console.print(f"[red]  {err}[/red]")

    # Date
    console.print(f"[dim]  (Press Enter for today: {get_today()})[/dim]")
    raw_date = console.input("[cyan]  Date (YYYY-MM-DD): [/cyan]").strip()
    if not raw_date:
        expense_date = get_today()
    else:
        ok, expense_date, err = validate_date_input(raw_date)
        if not ok:
            console.print(f"[red]  {err}[/red]")
            return

    note = console.input("[cyan]  Note (optional): [/cyan]").strip()

    try:
        expense = add_expense(title, amount, category, expense_date, note)
        console.print(f"\n[bold green]  ✓ Expense added![/bold green] ID: [yellow]{expense.id}[/yellow]")
    except Exception as e:
        console.print(f"[red]  Error: {e}[/red]")


# ─── View All Expenses ───────────────────────────────────────────────────────

def show_all_expenses():
    expenses = get_expenses()

    if not expenses:
        console.print(Panel("[yellow]No expenses found. Add one first![/yellow]", border_style="yellow"))
        return

    table = Table(
        title="All Expenses",
        box=box.ROUNDED,
        border_style="cyan",
        header_style="bold cyan",
        show_lines=True,
    )
    table.add_column("ID", style="dim", width=10)
    table.add_column("Title", style="white", max_width=25)
    table.add_column("Amount", style="green", justify="right")
    table.add_column("Category", style="yellow")
    table.add_column("Date", style="blue")
    table.add_column("Note", style="dim", max_width=20)

    for e in expenses:
        table.add_row(e.id, e.title, format_currency(e.amount), e.category, e.date, e.note or "-")

    console.print(table)


# ─── Delete Expense ──────────────────────────────────────────────────────────

def prompt_delete_expense():
    show_all_expenses()

    expense_id = console.input("\n[cyan]  Enter Expense ID to delete: [/cyan]").strip()
    if not expense_id:
        console.print("[red]  No ID entered.[/red]")
        return

    confirm = console.input(f"[yellow]  Delete expense '{expense_id}'? (y/n): [/yellow]").strip().lower()
    if confirm != "y":
        console.print("[dim]  Cancelled.[/dim]")
        return

    success = delete_expense(expense_id)
    if success:
        console.print(f"[bold green]  ✓ Expense {expense_id} deleted.[/bold green]")
    else:
        console.print(f"[red]  No expense found with ID '{expense_id}'.[/red]")


# ─── Category Summary ────────────────────────────────────────────────────────

def show_category_summary():
    rows = build_category_report()

    if not rows:
        console.print(Panel("[yellow]No data available.[/yellow]", border_style="yellow"))
        return

    table = Table(
        title="Category-wise Summary",
        box=box.ROUNDED,
        border_style="magenta",
        header_style="bold magenta",
    )
    table.add_column("Category", style="yellow")
    table.add_column("Total Spent", style="green", justify="right")
    table.add_column("# Entries", style="cyan", justify="center")

    for row in rows:
        table.add_row(row["category"], row["total"], str(row["count"]))

    console.print(table)


# ─── Monthly Analysis ────────────────────────────────────────────────────────

def show_monthly_analysis():
    rows = build_monthly_report()

    if not rows:
        console.print(Panel("[yellow]No data available.[/yellow]", border_style="yellow"))
        return

    table = Table(
        title="Monthly Spending Analysis",
        box=box.ROUNDED,
        border_style="blue",
        header_style="bold blue",
    )
    table.add_column("Month", style="cyan")
    table.add_column("Total Spent", style="green", justify="right")
    table.add_column("# Entries", style="yellow", justify="center")

    for row in rows:
        table.add_row(row["month"], row["total"], str(row["count"]))

    console.print(table)


# ─── Budget Status ───────────────────────────────────────────────────────────

def show_budget_status():
    current_month = get_current_month()
    is_over, total, limit = check_budget_warning(current_month)

    spent_str = format_currency(total)
    limit_str = format_currency(limit)
    remaining = limit - total

    if is_over:
        color = "red"
        status = f"⚠  OVER BUDGET by {format_currency(abs(remaining))}"
    elif remaining < limit * 0.2:
        color = "yellow"
        status = f"⚠  Only {format_currency(remaining)} remaining — getting close!"
    else:
        color = "green"
        status = f"✓  You have {format_currency(remaining)} left this month."

    content = (
        f"[bold]Month:[/bold]  {current_month}\n"
        f"[bold]Spent:[/bold]  {spent_str}\n"
        f"[bold]Limit:[/bold]  {limit_str}\n\n"
        f"[bold {color}]{status}[/bold {color}]"
    )
    console.print(Panel(content, title="[bold]Budget Status[/bold]", border_style=color))


# ─── Top Expenses ────────────────────────────────────────────────────────────

def show_top_expenses():
    rows = build_top_expenses_report(n=5)

    if not rows:
        console.print(Panel("[yellow]No data available.[/yellow]", border_style="yellow"))
        return

    table = Table(
        title="Top 5 Expenses",
        box=box.ROUNDED,
        border_style="red",
        header_style="bold red",
    )
    table.add_column("Title", style="white", max_width=25)
    table.add_column("Category", style="yellow")
    table.add_column("Amount", style="green", justify="right")
    table.add_column("Date", style="blue")

    for row in rows:
        table.add_row(row["title"], row["category"], row["amount"], row["date"])

    console.print(table)