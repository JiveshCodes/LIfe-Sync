"""
Study Planner module for LifeSync.
Manages assignments, homework, and exam schedules.
"""

from models.entities import AssignmentItem, ExamItem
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


class StudyPlanner:
    """Manages assignments, homework deadlines, and upcoming examination dates."""

    ASSIGNMENTS_FILE = "assignments.json"
    EXAMS_FILE = "exams.json"

    def __init__(self):
        self.assignments = []
        self.exams = []
        self.load()

    def load(self):
        a_data = StorageManager.load_json(self.ASSIGNMENTS_FILE, default_data=[])
        self.assignments = [AssignmentItem.from_dict(d) for d in a_data]

        e_data = StorageManager.load_json(self.EXAMS_FILE, default_data=[])
        self.exams = [ExamItem.from_dict(d) for d in e_data]

    def save_assignments(self):
        StorageManager.save_json(self.ASSIGNMENTS_FILE, [a.to_dict() for a in self.assignments])

    def save_exams(self):
        StorageManager.save_json(self.EXAMS_FILE, [e.to_dict() for e in self.exams])

    # ---- Assignments Methods ----
    def _next_assignment_id(self) -> int:
        return max([a.item_id for a in self.assignments], default=0) + 1

    def add_assignment(self):
        print_subbanner("Add Assignment / Homework")
        subject = get_string_input("Subject / Course")
        title = get_string_input("Assignment Title / Description")
        due_date = get_date_input("Due Date")
        notes = get_string_input("Additional Notes", required=False, default="None")

        item = AssignmentItem(
            item_id=self._next_assignment_id(),
            subject=subject,
            title=title,
            due_date=due_date,
            status="Pending",
            notes=notes,
        )
        self.assignments.append(item)
        self.save_assignments()
        StorageManager.log_activity(f"Added assignment: '{title}' for {subject}")
        print("\n[+] Assignment saved successfully!")

    def view_assignments(self):
        print_subbanner("List of Assignments")
        if not self.assignments:
            print("No assignments found.")
            return

        # Sort using lambda by due_date
        sorted_assignments = sorted(self.assignments, key=lambda a: a.due_date)
        print(f"{'ID':<4} | {'Subject':<15} | {'Title':<25} | {'Due Date':<12} | {'Status':<12} | {'Notes'}")
        print("-" * 85)
        for a in sorted_assignments:
            print(f"{a.item_id:<4} | {a.subject[:14]:<15} | {a.title[:23]:<25} | {a.due_date:<12} | {a.status:<12} | {a.notes}")

    def update_assignment_status(self):
        self.view_assignments()
        if not self.assignments:
            return

        aid = get_int_input("\nEnter Assignment ID to update")
        target = next((a for a in self.assignments if a.item_id == aid), None)
        if not target:
            print(f"[!] Assignment with ID {aid} not found.")
            return

        statuses = ["Pending", "In Progress", "Completed"]
        new_status = get_choice(f"Update Status for '{target.title}':", statuses)
        target.status = new_status
        self.save_assignments()
        StorageManager.log_activity(f"Updated status of assignment ID {aid} to {new_status}")
        print("\n[+] Assignment status updated successfully!")

    def delete_assignment(self):
        self.view_assignments()
        if not self.assignments:
            return

        aid = get_int_input("\nEnter Assignment ID to delete")
        initial_len = len(self.assignments)
        self.assignments = [a for a in self.assignments if a.item_id != aid]
        if len(self.assignments) < initial_len:
            self.save_assignments()
            StorageManager.log_activity(f"Deleted assignment ID {aid}")
            print("\n[+] Assignment deleted successfully!")
        else:
            print(f"[!] Assignment ID {aid} not found.")

    # ---- Exams Methods ----
    def _next_exam_id(self) -> int:
        return max([e.item_id for e in self.exams], default=0) + 1

    def add_exam(self):
        print_subbanner("Add Examination Schedule")
        subject = get_string_input("Subject / Course")
        exam_date = get_date_input("Exam Date")
        exam_time = get_string_input("Exam Time (e.g. 10:00 AM - 01:00 PM)")
        venue = get_string_input("Venue / Hall", required=False, default="Main Hall")
        syllabus = get_string_input("Syllabus / Units Covered", required=False, default="All Units")

        item = ExamItem(
            item_id=self._next_exam_id(),
            subject=subject,
            exam_date=exam_date,
            exam_time=exam_time,
            venue=venue,
            syllabus=syllabus,
        )
        self.exams.append(item)
        self.save_exams()
        StorageManager.log_activity(f"Added exam schedule: {subject} on {exam_date}")
        print("\n[+] Exam entry saved successfully!")

    def view_exams(self):
        print_subbanner("Upcoming Examination Schedule")
        if not self.exams:
            print("No examination records found.")
            return

        sorted_exams = sorted(self.exams, key=lambda e: e.exam_date)
        print(f"{'ID':<4} | {'Subject':<18} | {'Date':<12} | {'Time':<18} | {'Venue':<12} | {'Syllabus'}")
        print("-" * 85)
        for e in sorted_exams:
            print(f"{e.item_id:<4} | {e.subject[:16]:<18} | {e.exam_date:<12} | {e.exam_time:<18} | {e.venue:<12} | {e.syllabus}")

    def delete_exam(self):
        self.view_exams()
        if not self.exams:
            return

        eid = get_int_input("\nEnter Exam ID to delete")
        initial_len = len(self.exams)
        self.exams = [e for e in self.exams if e.item_id != eid]
        if len(self.exams) < initial_len:
            self.save_exams()
            StorageManager.log_activity(f"Deleted exam ID {eid}")
            print("\n[+] Exam entry deleted successfully!")
        else:
            print(f"[!] Exam ID {eid} not found.")

    def run_menu(self):
        while True:
            print_banner("Study Planner (Assignments & Exams)")
            print("1. View Assignments")
            print("2. Add Assignment")
            print("3. Update Assignment Status")
            print("4. Delete Assignment")
            print("5. View Examination Schedule")
            print("6. Add Examination Entry")
            print("7. Delete Examination Entry")
            print("0. Back to Main Menu")

            choice = get_string_input("Select an option", required=True)
            if choice == "1":
                self.view_assignments()
                pause_prompt()
            elif choice == "2":
                self.add_assignment()
                pause_prompt()
            elif choice == "3":
                self.update_assignment_status()
                pause_prompt()
            elif choice == "4":
                self.delete_assignment()
                pause_prompt()
            elif choice == "5":
                self.view_exams()
                pause_prompt()
            elif choice == "6":
                self.add_exam()
                pause_prompt()
            elif choice == "7":
                self.delete_exam()
                pause_prompt()
            elif choice == "0":
                break
            else:
                print("[!] Invalid option. Please try again.")
