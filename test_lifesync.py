"""
Automated unit test suite verifying all LifeSync core components and operations.
Includes tests for Schedule, Budget, Tasks, Diary, Notes, and Backup/Restore.
"""

import unittest
import os

from modules.storage import StorageManager, REPORTS_DIR
from models.entities import (
    ScheduleItem,
    TransactionItem,
    TaskItem,
    DiaryEntry,
    NoteItem,
)
from modules.schedule_manager import ScheduleManager
from modules.study_planner import StudyPlanner
from modules.budget_manager import BudgetManager
from modules.task_manager import TaskManager
from modules.reminder_manager import ReminderGoalManager
from modules.diary_manager import DiaryManager
from modules.notes_manager import NotesManager


class TestLifeSync(unittest.TestCase):
    def setUp(self):
        self.schedule_mgr = ScheduleManager()
        self.study_mgr = StudyPlanner()
        self.budget_mgr = BudgetManager()
        self.task_mgr = TaskManager()
        self.reminder_mgr = ReminderGoalManager()
        self.diary_mgr = DiaryManager()
        self.notes_mgr = NotesManager()

    def test_schedule_flow(self):
        item = ScheduleItem(999, "Monday", "CAP 460 Python", "09:00 AM", "10:00 AM", "Room 301", "Mrs. Isha Bhatt")
        self.schedule_mgr.items.append(item)
        self.schedule_mgr.save()
        self.schedule_mgr.load()
        found = any(it.subject == "CAP 460 Python" and it.item_id == 999 for it in self.schedule_mgr.items)
        self.assertTrue(found)

        # Cleanup
        self.schedule_mgr.items = [it for it in self.schedule_mgr.items if it.item_id != 999]
        self.schedule_mgr.save()

    def test_budget_calculations(self):
        t1 = TransactionItem(1001, "Income", "Allowance", 5000.0, "2026-11-25", "Monthly allowance")
        t2 = TransactionItem(1002, "Expense", "Books/Education", 1200.0, "2026-11-25", "Python Book")
        self.budget_mgr.transactions.extend([t1, t2])
        self.budget_mgr.save()

        income, expense, balance = self.budget_mgr.calculate_balance()
        self.assertGreaterEqual(income, 5000.0)
        self.assertGreaterEqual(expense, 1200.0)

        # Test CSV export
        self.budget_mgr.export_csv_report()
        csv_file = os.path.join(REPORTS_DIR, "expenses_report.csv")
        self.assertTrue(os.path.exists(csv_file))

        # Cleanup
        self.budget_mgr.transactions = [t for t in self.budget_mgr.transactions if t.item_id not in (1001, 1002)]
        self.budget_mgr.save()

    def test_tasks_flow(self):
        task = TaskItem(2001, "Finish CAP 460 Assignment", "High", False, "2026-11-30")
        self.task_mgr.tasks.append(task)
        self.task_mgr.save()
        self.task_mgr.load()

        found = next((t for t in self.task_mgr.tasks if t.item_id == 2001), None)
        self.assertIsNotNone(found)
        self.assertEqual(found.priority, "High")

        # Cleanup
        self.task_mgr.tasks = [t for t in self.task_mgr.tasks if t.item_id != 2001]
        self.task_mgr.save()

    def test_diary_flow(self):
        entry = DiaryEntry(
            item_id=3001,
            entry_date="2026-11-30",
            title="Reflections on Python Project",
            content="Upgraded LifeSync to personal diary and note scratchpad.",
            mood="Productive",
            gratitude="Grateful for learning programming cleanly.",
            tags=["coding", "personal"],
        )
        self.diary_mgr.entries.append(entry)
        self.diary_mgr.save()
        self.diary_mgr.load()

        found = next((e for e in self.diary_mgr.entries if e.item_id == 3001), None)
        self.assertIsNotNone(found)
        self.assertEqual(found.mood, "Productive")
        self.assertEqual(found.mood_emoji, "⚡")

        # Cleanup
        self.diary_mgr.entries = [e for e in self.diary_mgr.entries if e.item_id != 3001]
        self.diary_mgr.save()

    def test_notes_flow(self):
        note = NoteItem(
            item_id=4001,
            title="Python Decorators & Generators",
            content="Remember to revise how @property and __repr__ work in Python.",
            category="Study / Coding",
            is_pinned=True,
        )
        self.notes_mgr.notes.append(note)
        self.notes_mgr.save()
        self.notes_mgr.load()

        found = next((n for n in self.notes_mgr.notes if n.item_id == 4001), None)
        self.assertIsNotNone(found)
        self.assertTrue(found.is_pinned)

        # Cleanup
        self.notes_mgr.notes = [n for n in self.notes_mgr.notes if n.item_id != 4001]
        self.notes_mgr.save()

    def test_backup_and_restore(self):
        backup_file = StorageManager.create_binary_backup("test_backup.bak")
        self.assertTrue(os.path.exists(backup_file))
        res = StorageManager.restore_binary_backup(backup_file)
        self.assertTrue(res)

        if os.path.exists(backup_file):
            os.remove(backup_file)


if __name__ == "__main__":
    unittest.main()
