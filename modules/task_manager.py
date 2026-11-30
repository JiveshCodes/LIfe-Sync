"""
Task Management module for LifeSync.
Handles daily to-do tasks, priorities, completion status, and task editing.
"""

from models.entities import TaskItem
from modules.storage import StorageManager
from modules.helpers import (
    print_banner,
    print_subbanner,
    get_string_input,
    get_int_input,
    get_date_input,
    get_choice,
    pause_prompt,
)


class TaskManager:
    """Handles daily to-do tasks, priorities, filtering, and status updates."""

    TASKS_FILE = "tasks.json"

    def __init__(self):
        self.tasks = []
        self.load()

    def load(self):
        data = StorageManager.load_json(self.TASKS_FILE, default_data=[])
        self.tasks = [TaskItem.from_dict(d) for d in data]

    def save(self):
        StorageManager.save_json(self.TASKS_FILE, [t.to_dict() for t in self.tasks])

    def _next_id(self) -> int:
        return max([t.item_id for t in self.tasks], default=0) + 1

    def add_task(self):
        print_subbanner("Add New Task")
        title = get_string_input("Task Title / Description")
        priority = get_choice("Priority Level:", TaskItem.PRIORITIES)
        due_date = get_date_input("Due Date (Optional)", allow_empty=True)

        task = TaskItem(
            item_id=self._next_id(),
            title=title,
            priority=priority,
            completed=False,
            due_date=due_date,
        )
        self.tasks.append(task)
        self.save()
        StorageManager.log_activity(f"Added task: '{title}' [{priority} priority]")
        print("\n[+] Task created successfully!")

    def view_tasks(self, filter_completed: bool = None):
        if filter_completed is None:
            print_subbanner("All Tasks")
        elif filter_completed:
            print_subbanner("Completed Tasks")
        else:
            print_subbanner("Pending Tasks")

        if not self.tasks:
            print("No tasks recorded.")
            return

        filtered = [t for t in self.tasks if filter_completed is None or t.completed == filter_completed]
        if not filtered:
            print("No tasks found matching this criteria.")
            return

        # Sort: pending first, then high to low priority
        prio_weights = {"High": 1, "Medium": 2, "Low": 3}
        filtered.sort(key=lambda t: (t.completed, prio_weights.get(t.priority, 2)))

        print(f"{'ID':<4} | {'Status':<10} | {'Priority':<10} | {'Due Date':<12} | {'Task Title'}")
        print("-" * 75)
        for t in filtered:
            status_symbol = "[X] Done" if t.completed else "[ ] Open"
            due_str = t.due_date if t.due_date else "No deadline"
            print(f"{t.item_id:<4} | {status_symbol:<10} | {t.priority:<10} | {due_str:<12} | {t.title}")

    def toggle_task(self):
        self.view_tasks()
        if not self.tasks:
            return

        tid = get_int_input("\nEnter Task ID to toggle complete/incomplete")
        target = next((t for t in self.tasks if t.item_id == tid), None)
        if not target:
            print(f"[!] Task ID {tid} not found.")
            return

        target.completed = not target.completed
        state_str = "completed" if target.completed else "reopened (pending)"
        self.save()
        StorageManager.log_activity(f"Marked task ID {tid} as {state_str}")
        print(f"\n[+] Task '{target.title}' marked as {state_str}!")

    def edit_task(self):
        self.view_tasks()
        if not self.tasks:
            return

        tid = get_int_input("\nEnter Task ID to edit")
        target = next((t for t in self.tasks if t.item_id == tid), None)
        if not target:
            print(f"[!] Task ID {tid} not found.")
            return

        print(f"\nEditing Task ID {tid}:")
        new_title = get_string_input("New Title", default=target.title)
        new_prio = get_choice(f"Priority (Current: {target.priority})", TaskItem.PRIORITIES)
        new_due = get_date_input("Due Date", default_today=False, allow_empty=True)

        target.title = new_title
        target.priority = new_prio
        if new_due:
            target.due_date = new_due

        self.save()
        StorageManager.log_activity(f"Edited task ID {tid}")
        print("\n[+] Task details updated successfully!")

    def delete_task(self):
        self.view_tasks()
        if not self.tasks:
            return

        tid = get_int_input("\nEnter Task ID to delete")
        initial_len = len(self.tasks)
        self.tasks = [t for t in self.tasks if t.item_id != tid]
        if len(self.tasks) < initial_len:
            self.save()
            StorageManager.log_activity(f"Deleted task ID {tid}")
            print("\n[+] Task deleted successfully!")
        else:
            print(f"[!] Task ID {tid} not found.")

    def run_menu(self):
        while True:
            print_banner("Task Management (To-Do)")
            print("1. View All Tasks")
            print("2. View Pending Tasks Only")
            print("3. View Completed Tasks Only")
            print("4. Add New Task")
            print("5. Mark Task Complete / Incomplete")
            print("6. Edit Task")
            print("7. Delete Task")
            print("0. Back to Main Menu")

            choice = get_string_input("Select an option", required=True)
            if choice == "1":
                self.view_tasks()
                pause_prompt()
            elif choice == "2":
                self.view_tasks(filter_completed=False)
                pause_prompt()
            elif choice == "3":
                self.view_tasks(filter_completed=True)
                pause_prompt()
            elif choice == "4":
                self.add_task()
                pause_prompt()
            elif choice == "5":
                self.toggle_task()
                pause_prompt()
            elif choice == "6":
                self.edit_task()
                pause_prompt()
            elif choice == "7":
                self.delete_task()
                pause_prompt()
            elif choice == "0":
                break
            else:
                print("[!] Invalid option. Please try again.")
