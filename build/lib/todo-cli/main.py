# todo_cli/main.py
import argparse
import json
from pathlib import Path
from rich.console import Console
from rich.table import Table

DATA_FILE = Path.home() / ".todo_tasks.json"
console = Console()

def load_tasks():
    if DATA_FILE.exists():
        return json.loads(DATA_FILE.read_text())
    return []

def save_tasks(tasks):
    DATA_FILE.write_text(json.dumps(tasks, indent=2))

def add_task(task):
    tasks = load_tasks()
    new_id = len(tasks) + 1
    tasks.append({"id": new_id, "task": task, "done": False})
    save_tasks(tasks)
    console.print(f"[green]✅ Added task:[/green] {task}")

def list_tasks():
    tasks = load_tasks()
    if not tasks:
        console.print("[green]🎉 No tasks yet![/green]")
        return
    
    table = Table(title="Your Tasks")
    table.add_column("ID", style="cyan", justify="right")
    table.add_column("Task", style="magenta")
    table.add_column("Status", style="green")

    for t in tasks:
        status = "✅ Done" if t["done"] else "❌ [red]Pending[/red]"
        table.add_row(str(t["id"]), t["task"], status)

    console.print(table)

def mark_done(task_id):
    tasks = load_tasks()
    for t in tasks:
        if t["id"] == task_id:
            t["done"] = True
            save_tasks(tasks)
            console.print(f"[cyan]✅ Marked task {task_id} as done[/cyan]")
            return
    console.print(f"[red]⚠️ Invalid task ID:[/red] {task_id}")

def delete_task(task_id):
    tasks = load_tasks()
    for i, t in enumerate(tasks):
        if t["id"] == task_id:
            deleted = tasks.pop(i)
            save_tasks(tasks)
            console.print(f"[red]🗑️ Deleted task:[/red] {deleted['task']}")
            return
    console.print(f"[red]⚠️ Invalid task ID:[/red] {task_id}")

def show_welcome():
    console.print("\n[yellow bold]Welcome to Todo CLI! 📋[/yellow bold]")
    console.print("Plan Your Day with the fun and colorful To-Do manager.\n")
    console.print("[cyan]Please Use The Below Commands:[/cyan]")
    console.print("  todo add \"Task name\"     → Add a new task")
    console.print("  todo list                 → List all tasks")
    console.print("  todo done <id>            → Mark a task as done")
    console.print("  todo delete <id>          → Delete a task")
    console.print("\nUse [green]--help[/green] on any command for details.\n")

def main():
    parser = argparse.ArgumentParser(
        description="A colorful To-Do CLI built with ❤️ and Rich."
    )
    subparsers = parser.add_subparsers(dest="command")

    subparsers.add_parser("list", help="List all tasks")
    add_parser = subparsers.add_parser("add", help="Add a new task")
    add_parser.add_argument("task", help="Task description")

    done_parser = subparsers.add_parser("done", help="Mark a task as done")
    done_parser.add_argument("id", type=int, help="Task ID")

    delete_parser = subparsers.add_parser("delete", help="Delete a task")
    delete_parser.add_argument("id", type=int, help="Task ID")

    args = parser.parse_args()

    if not args.command:
        show_welcome()
        return

    if args.command == "add":
        add_task(args.task)
    elif args.command == "list":
        list_tasks()
    elif args.command == "done":
        mark_done(args.id)
    elif args.command == "delete":
        delete_task(args.id)
    else:
        show_welcome()

if __name__ == "__main__":
    main()
