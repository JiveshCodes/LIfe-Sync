"""
LifeSync – Personal Life Management System Using Python
Main Application Entry Point.

Course: CAP 460 - Basics of Python
Author: Jivesh Gupta
"""

import sys
import os

# Add root folder to sys.path to ensure module imports resolve cleanly
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from modules.storage import StorageManager
from modules.schedule_manager import ScheduleManager
from modules.study_planner import StudyPlanner
from modules.budget_manager import BudgetManager
from modules.task_manager import TaskManager
from modules.reminder_manager import ReminderGoalManager
from modules.diary_manager import DiaryManager
from modules.notes_manager import NotesManager
from modules.report_manager import ReportBackupManager
from modules.helpers import print_banner, get_string_input


class LifeSyncApp:
    """Main orchestrator for the LifeSync personal management system."""

    def __init__(self):
        StorageManager.log_activity("Application started.")
        self.schedule_mgr = ScheduleManager()
        self.study_mgr = StudyPlanner()
        self.budget_mgr = BudgetManager()
        self.task_mgr = TaskManager()
        self.reminder_mgr = ReminderGoalManager()
        self.diary_mgr = DiaryManager()
        self.notes_mgr = NotesManager()
        self.report_mgr = ReportBackupManager(
            self.schedule_mgr,
            self.study_mgr,
            self.budget_mgr,
            self.task_mgr,
            self.reminder_mgr,
            self.diary_mgr,
            self.notes_mgr,
        )

    def display_welcome(self):
        print("""
=================================================================
   __    _  __         ____                     
  / /   (_)/ _|___    / __/_  ______  _____     
 / /   / /  _/ _ \\  _\\ \\/ / / / __ \\/ ___/     
/ /___/ /  //  __/ /___/ /_/ / / / / /__        
/_____/_/_/  \\___/ /____/\\__, /_/ /_/\\___/        
                        /____/                   
        Personal Life Management System
   CAP 460 - Basics of Python Project (LPU)
=================================================================
        """)

    def run(self):
        self.display_welcome()

        while True:
            print_banner("LifeSync Main Menu")
            print(" 1. Class Schedule & Timetable")
            print(" 2. Study Planner (Assignments & Exams)")
            print(" 3. Budget & Expense Management")
            print(" 4. Task Management (To-Do List)")
            print(" 5. Reminders & Personal Goals")
            print(" 6. Personal Diary & Reflection Journal  [NEW 📖]")
            print(" 7. Quick Notes & Scratchpad             [NEW 💡]")
            print(" 8. Reports, Activity Logs & Backup")
            print(" 0. Exit Application")
            print("-" * 65)

            choice = get_string_input("Enter your choice (0-8)", required=True)

            try:
                if choice == "1":
                    self.schedule_mgr.run_menu()
                elif choice == "2":
                    self.study_mgr.run_menu()
                elif choice == "3":
                    self.budget_mgr.run_menu()
                elif choice == "4":
                    self.task_mgr.run_menu()
                elif choice == "5":
                    self.reminder_mgr.run_menu()
                elif choice == "6":
                    self.diary_mgr.run_menu()
                elif choice == "7":
                    self.notes_mgr.run_menu()
                elif choice == "8":
                    self.report_mgr.run_menu()
                elif choice == "0":
                    print("\n[*] Saving session data and closing LifeSync...")
                    StorageManager.log_activity("Application exited gracefully.")
                    print("[+] Thank you for using LifeSync! Have a productive day ahead.\n")
                    break
                else:
                    print("[!] Invalid option. Please select a number between 0 and 6.")
            except KeyboardInterrupt:
                print("\n\n[*] Operation interrupted. Returning to main menu.")
            except Exception as e:
                print(f"\n[!] An unexpected error occurred: {e}")
                StorageManager.log_activity(f"Unhandled error: {e}")


def main():
    app = LifeSyncApp()
    app.run()


if __name__ == "__main__":
    main()
