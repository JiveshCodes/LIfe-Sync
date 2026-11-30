"""
Reminders & Personal Goals module for LifeSync.
Keeps track of important dates, deadlines, personal goals, and milestones.
"""

from datetime import datetime
from models.entities import ReminderItem, GoalItem
from modules.storage import StorageManager
from modules.helpers import (
    print_banner,
    print_subbanner,
    get_string_input,
    get_int_input,
    get_date_input,
    pause_prompt,
)


class ReminderGoalManager:
    """Handles both important date reminders and personal goal tracking."""

    REMINDERS_FILE = "reminders.json"
    GOALS_FILE = "goals.json"

    def __init__(self):
        self.reminders = []
        self.goals = []
        self.load()

    def load(self):
        r_data = StorageManager.load_json(self.REMINDERS_FILE, default_data=[])
        self.reminders = [ReminderItem.from_dict(d) for d in r_data]

        g_data = StorageManager.load_json(self.GOALS_FILE, default_data=[])
        self.goals = [GoalItem.from_dict(d) for d in g_data]

    def save_reminders(self):
        StorageManager.save_json(self.REMINDERS_FILE, [r.to_dict() for r in self.reminders])

    def save_goals(self):
        StorageManager.save_json(self.GOALS_FILE, [g.to_dict() for g in self.goals])

    # ---- Reminders ----
    def _next_reminder_id(self) -> int:
        return max([r.item_id for r in self.reminders], default=0) + 1

    def add_reminder(self):
        print_subbanner("Add Important Date / Reminder")
        title = get_string_input("Event / Reminder Title")
        event_date = get_date_input("Event Date")
        note = get_string_input("Note / Details", required=False, default="None")

        item = ReminderItem(
            item_id=self._next_reminder_id(),
            title=title,
            event_date=event_date,
            note=note,
        )
        self.reminders.append(item)
        self.save_reminders()
        StorageManager.log_activity(f"Added reminder: '{title}' on {event_date}")
        print("\n[+] Reminder saved successfully!")

    def view_reminders(self):
        print_subbanner("Important Dates & Reminders")
        if not self.reminders:
            print("No reminders set.")
            return

        sorted_reminders = sorted(self.reminders, key=lambda r: r.event_date)
        today = datetime.today().date()

        print(f"{'ID':<4} | {'Event Date':<12} | {'Days Left':<12} | {'Title':<25} | {'Note'}")
        print("-" * 75)
        for r in sorted_reminders:
            try:
                ev_date = datetime.strptime(r.event_date, "%Y-%m-%d").date()
                delta = (ev_date - today).days
                if delta < 0:
                    left_str = f"Passed ({abs(delta)}d ago)"
                elif delta == 0:
                    left_str = "TODAY!"
                else:
                    left_str = f"{delta} days"
            except ValueError:
                left_str = "N/A"

            print(f"{r.item_id:<4} | {r.event_date:<12} | {left_str:<12} | {r.title[:23]:<25} | {r.note}")

    def delete_reminder(self):
        self.view_reminders()
        if not self.reminders:
            return

        rid = get_int_input("\nEnter Reminder ID to delete")
        initial_len = len(self.reminders)
        self.reminders = [r for r in self.reminders if r.item_id != rid]
        if len(self.reminders) < initial_len:
            self.save_reminders()
            StorageManager.log_activity(f"Deleted reminder ID {rid}")
            print("\n[+] Reminder deleted successfully!")
        else:
            print(f"[!] Reminder ID {rid} not found.")

    # ---- Goals ----
    def _next_goal_id(self) -> int:
        return max([g.item_id for g in self.goals], default=0) + 1

    def add_goal(self):
        print_subbanner("Add Personal Goal / Target")
        title = get_string_input("Goal Title (e.g. Read 2 chapters of Python, Save ₹2000)")
        target_date = get_date_input("Target Date")
        progress = get_int_input("Initial Progress (0 - 100%)", min_val=0, max_val=100, default=0)

        status = "Completed" if progress == 100 else "In Progress"
        item = GoalItem(
            item_id=self._next_goal_id(),
            title=title,
            target_date=target_date,
            progress=progress,
            status=status,
        )
        self.goals.append(item)
        self.save_goals()
        StorageManager.log_activity(f"Added goal: '{title}' target {target_date}")
        print("\n[+] Goal saved successfully!")

    def view_goals(self):
        print_subbanner("Personal Goals & Progress")
        if not self.goals:
            print("No goals recorded.")
            return

        print(f"{'ID':<4} | {'Status':<14} | {'Progress':<18} | {'Target Date':<12} | {'Goal Title'}")
        print("-" * 75)
        for g in self.goals:
            # Render a mini text progress bar [====    ]
            filled = int(g.progress / 10)
            bar = "[" + "=" * filled + " " * (10 - filled) + f"] {g.progress}%"
            print(f"{g.item_id:<4} | {g.status:<14} | {bar:<18} | {g.target_date:<12} | {g.title}")

    def update_goal_progress(self):
        self.view_goals()
        if not self.goals:
            return

        gid = get_int_input("\nEnter Goal ID to update progress")
        target = next((g for g in self.goals if g.item_id == gid), None)
        if not target:
            print(f"[!] Goal ID {gid} not found.")
            return

        new_prog = get_int_input(f"Enter new progress for '{target.title}' (0-100%)", min_val=0, max_val=100)
        target.progress = new_prog
        target.status = "Completed" if new_prog == 100 else "In Progress"
        self.save_goals()
        StorageManager.log_activity(f"Updated goal ID {gid} progress to {new_prog}%")
        print(f"\n[+] Goal progress updated to {new_prog}% ({target.status})!")

    def delete_goal(self):
        self.view_goals()
        if not self.goals:
            return

        gid = get_int_input("\nEnter Goal ID to delete")
        initial_len = len(self.goals)
        self.goals = [g for g in self.goals if g.item_id != gid]
        if len(self.goals) < initial_len:
            self.save_goals()
            StorageManager.log_activity(f"Deleted goal ID {gid}")
            print("\n[+] Goal deleted successfully!")
        else:
            print(f"[!] Goal ID {gid} not found.")

    def run_menu(self):
        while True:
            print_banner("Reminders & Personal Goals")
            print("1. View Important Reminders")
            print("2. Add Reminder")
            print("3. Delete Reminder")
            print("4. View Personal Goals & Progress")
            print("5. Add Personal Goal")
            print("6. Update Goal Progress")
            print("7. Delete Goal")
            print("0. Back to Main Menu")

            choice = get_string_input("Select an option", required=True)
            if choice == "1":
                self.view_reminders()
                pause_prompt()
            elif choice == "2":
                self.add_reminder()
                pause_prompt()
            elif choice == "3":
                self.delete_reminder()
                pause_prompt()
            elif choice == "4":
                self.view_goals()
                pause_prompt()
            elif choice == "5":
                self.add_goal()
                pause_prompt()
            elif choice == "6":
                self.update_goal_progress()
                pause_prompt()
            elif choice == "7":
                self.delete_goal()
                pause_prompt()
            elif choice == "0":
                break
            else:
                print("[!] Invalid option. Please try again.")
