"""
This module handles all rich-based console user interface interactions.
"""
from typing import List, Tuple, Optional
from datetime import datetime
from src.models import Task
from rich.console import Console
from rich.table import Table
from rich.prompt import Prompt, Confirm, IntPrompt
from rich.text import Text

# Initialize Rich Console
console = Console()

def display_menu():
    """Prints the main menu options using rich."""
    console.print("\n--- [bold cyan]Todo List Menu[/bold cyan] ---")
    console.print("1. [bold green]Add Task[/bold green]")
    console.print("2. [bold blue]List All Tasks[/bold blue]")
    console.print("3. [bold yellow]Update Task[/bold yellow]")
    console.print("4. [bold magenta]Mark Task as Complete/Incomplete[/bold magenta]")
    console.print("5. [bold red]Delete Task[/bold red]")
    console.print("0. [bold gray]Exit[/bold gray]")

def get_user_choice() -> str:
    """Prompts the user for their menu choice."""
    return Prompt.ask("[bold]Enter your choice[/bold]", choices=["1", "2", "3", "4", "5", "0"], default="2")

def display_tasks(tasks: List[Task]):
    """Prints a formatted table of tasks using rich."""
    if not tasks:
        console.print("\n[yellow]No tasks in the list.[/yellow]")
        return

    table = Table(title="[bold]Your Tasks[/bold]", show_header=True, header_style="bold magenta")
    table.add_column("ID", style="dim", width=4)
    table.add_column("Title", style="bold", min_width=20)
    table.add_column("Priority", width=10)
    table.add_column("Tags", style="blue", width=20)
    table.add_column("Due Date", width=20)
    table.add_column("Status", width=12)

    priority_styles = {"high": "bold red", "medium": "yellow", "low": "cyan"}
    now = datetime.now()

    for task in tasks:
        priority_style = priority_styles.get(task.priority, "white")
        
        status_text = Text("✓ Done", style="bold green") if task.completed else Text("Pending")
        
        row_style = ""
        if not task.completed and task.due_datetime and task.due_datetime < now:
            row_style = "on red"
        
        due_str = task.due_datetime.strftime("%Y-%m-%d %H:%M") if task.due_datetime else "N/A"
        
        table.add_row(
            str(task.id),
            task.title,
            Text(task.priority.capitalize(), style=priority_style),
            ", ".join(task.tags),
            due_str,
            status_text,
            style=row_style
        )
    
    console.print(table)

def get_new_task_details() -> Tuple[str, str, str, List[str], Optional[datetime]]:
    """Prompts for new task details using rich prompts."""
    title = Prompt.ask("[bold]Enter task title[/bold]")
    description = Prompt.ask("[bold]Enter task description[/bold]")
    priority = Prompt.ask(
        "[bold]Priority[/bold]", choices=["low", "medium", "high"], default="medium"
    )
    tags_str = Prompt.ask("[bold]Tags (comma-separated)[/bold]", default="")
    tags = [tag.strip() for tag in tags_str.split(",") if tag.strip()]

    due_datetime = None
    if Confirm.ask("[bold]Add a due date?[/bold]"):
        while True:
            due_str = Prompt.ask("[bold]Enter due date (YYYY-MM-DD HH:MM)[/bold]")
            try:
                if due_str:
                    due_datetime = datetime.strptime(due_str, "%Y-%m-%d %H:%M")
                    break
                else:
                    break # Allow empty due date
            except ValueError:
                console.print("[red]Invalid date format. Please try again.[/red]")
                
    return title, description, priority, tags, due_datetime

def get_task_id_from_user() -> int:
    """Prompts the user to enter a valid task ID."""
    return IntPrompt.ask("[bold]Enter the task ID[/bold]", console=console)


def get_update_task_details() -> Tuple[int, str, str, str, List[str], Optional[datetime]]:
    """Gets the task ID and new details for an update."""
    task_id = get_task_id_from_user()
    console.print(f"\n[bold]Updating Task ID: {task_id}[/bold]")
    title, description, priority, tags, due_datetime = get_new_task_details()
    return task_id, title, description, priority, tags, due_datetime

def display_message(message: str):
    """Displays a generic success message."""
    console.print(f"\n[green]✓ {message}[/green]")

def display_error(message: str):
    """Displays an error message."""
    console.print(f"\n[bold red]✗ ERROR: {message}[/bold red]")
