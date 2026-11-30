"""
Reports, File Handling & Backup Management module for LifeSync.
Generates comprehensive summaries, manages activity text logs, and handles binary backup/restore.
"""

import os
from modules.storage import StorageManager, BACKUP_DIR, LOGS_DIR, REPORTS_DIR, DATA_DIR
from modules.helpers import (
    print_banner,
    print_subbanner,
    get_string_input,
    get_int_input,
    pause_prompt,
)


class ReportBackupManager:
    """Provides high-level dashboard reports, file operations, and binary backup/restore."""

    def __init__(self, schedule_mgr, study_mgr, budget_mgr, task_mgr, reminder_mgr, diary_mgr=None, notes_mgr=None):
        self.schedule_mgr = schedule_mgr
        self.study_mgr = study_mgr
        self.budget_mgr = budget_mgr
        self.task_mgr = task_mgr
        self.reminder_mgr = reminder_mgr
        self.diary_mgr = diary_mgr
        self.notes_mgr = notes_mgr

    def view_dashboard_summary(self):
        """Displays a consolidated summary across all modules."""
        print_banner("LifeSync Consolidated Dashboard")

        # Class counts
        total_classes = len(self.schedule_mgr.items)
        print(f"[*] Timetable Classes Scheduled : {total_classes}")

        # Study counts
        total_assignments = len(self.study_mgr.assignments)
        pending_assignments = sum(1 for a in self.study_mgr.assignments if a.status.lower() != "completed")
        total_exams = len(self.study_mgr.exams)
        print(f"[*] Study Planner               : {total_assignments} assignments ({pending_assignments} pending), {total_exams} upcoming exams")

        # Task counts
        total_tasks = len(self.task_mgr.tasks)
        pending_tasks = sum(1 for t in self.task_mgr.tasks if not t.completed)
        completed_tasks = total_tasks - pending_tasks
        pct_tasks = (completed_tasks / total_tasks * 100) if total_tasks > 0 else 0
        print(f"[*] Daily Tasks                 : {completed_tasks}/{total_tasks} completed ({pct_tasks:.0f}%)")

        # Financial Summary
        inc, exp, bal = self.budget_mgr.calculate_balance()
        status_tag = "SURPLUS" if bal >= 0 else "DEFICIT"
        print(f"[*] Financial Status            : Income: ₹{inc:.2f} | Expense: ₹{exp:.2f} | Balance: ₹{bal:.2f} [{status_tag}]")

        # Goals & Reminders
        active_goals = len(self.reminder_mgr.goals)
        active_reminders = len(self.reminder_mgr.reminders)
        print(f"[*] Goals & Reminders           : {active_goals} active goals, {active_reminders} reminders tracked")

        # Diary & Notes
        if self.diary_mgr:
            print(f"[*] Personal Journal            : {len(self.diary_mgr.entries)} reflection entries written")
        if self.notes_mgr:
            pinned = sum(1 for n in self.notes_mgr.notes if n.is_pinned)
            print(f"[*] Quick Notes & Ideas         : {len(self.notes_mgr.notes)} saved ({pinned} pinned to top)")

        print("=" * 65)

    def view_activity_logs(self):
        """Demonstrates reading and displaying lines from the activity log text file."""
        print_subbanner("Recent Application Activity Logs (Text File)")
        lines = StorageManager.read_activity_log(max_lines=30)
        if not lines:
            print("No activity logs recorded yet.")
            return

        for line in lines:
            print(line, end="")

    def create_backup(self):
        """Creates a binary backup (.bak) of all JSON datasets."""
        print_subbanner("Create Binary Backup")
        custom_name = get_string_input("Enter custom backup filename (Press Enter for timestamped default)", required=False)
        if custom_name and not custom_name.endswith(".bak"):
            custom_name += ".bak"

        try:
            backup_file = StorageManager.create_binary_backup(backup_name=custom_name if custom_name else None)
            print(f"\n[+] Binary backup successfully created at:\n    {backup_file}")
        except Exception as e:
            print(f"[!] Error creating backup: {e}")

    def restore_backup(self):
        """Restores application data from an existing binary backup file."""
        print_subbanner("Restore from Binary Backup")
        backups = StorageManager.list_backups()
        if not backups:
            print("No backup files (.bak) found in the backups/ directory.")
            return

        print("Available Backups:")
        for idx, bname in enumerate(backups, 1):
            print(f"  [{idx}] {bname}")

        choice_idx = get_int_input("Choose backup number to restore", min_val=1, max_val=len(backups))
        selected_file = os.path.join(BACKUP_DIR, backups[choice_idx - 1])

        confirm = get_string_input(f"Are you sure you want to restore from '{backups[choice_idx - 1]}'? (yes/no)").lower()
        if confirm in ["y", "yes"]:
            try:
                StorageManager.restore_binary_backup(selected_file)
                # Reload all in-memory managers
                self.schedule_mgr.load()
                self.study_mgr.load()
                self.budget_mgr.load()
                self.task_mgr.load()
                self.reminder_mgr.load()
                if self.diary_mgr:
                    self.diary_mgr.load()
                if self.notes_mgr:
                    self.notes_mgr.load()
                print("\n[+] Application successfully restored from backup!")
            except Exception as e:
                print(f"[!] Error restoring backup: {e}")
        else:
            print("[*] Restore operation cancelled.")

    def run_menu(self):
        while True:
            print_banner("Reports, Logs & Backup Management")
            print("1. View Consolidated Dashboard Summary")
            print("2. View Application Activity Logs (Text File)")
            print("3. Export Financial Report to CSV")
            print("4. Create Binary Data Backup (.bak)")
            print("5. Restore Data from Binary Backup")
            print("0. Back to Main Menu")

            choice = get_string_input("Select an option", required=True)
            if choice == "1":
                self.view_dashboard_summary()
                pause_prompt()
            elif choice == "2":
                self.view_activity_logs()
                pause_prompt()
            elif choice == "3":
                self.budget_mgr.export_csv_report()
                pause_prompt()
            elif choice == "4":
                self.create_backup()
                pause_prompt()
            elif choice == "5":
                self.restore_backup()
                pause_prompt()
            elif choice == "0":
                break
            else:
                print("[!] Invalid option. Please try again.")
