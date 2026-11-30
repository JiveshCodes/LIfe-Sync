"""
Class Schedule & Timetable management module.
Demonstrates lists, dictionaries, lambda sorting, input validation, and file persistence.
"""

from models.entities import ScheduleItem
from modules.storage import StorageManager
from modules.helpers import (
    print_banner,
    print_subbanner,
    get_string_input,
    get_int_input,
    get_choice,
    pause_prompt,
)


class ScheduleManager:
    """Handles adding, viewing, updating, and removing class timetable schedules."""

    FILE_NAME = "schedule.json"

    def __init__(self):
        self.items = []
        self.load()

    def load(self):
        data = StorageManager.load_json(self.FILE_NAME, default_data=[])
        self.items = [ScheduleItem.from_dict(d) for d in data]

    def save(self):
        data = [item.to_dict() for item in self.items]
        StorageManager.save_json(self.FILE_NAME, data)

    def _next_id(self) -> int:
        return max([item.item_id for item in self.items], default=0) + 1

    def add_schedule(self):
        print_subbanner("Add New Class Schedule")
        day = get_choice("Select Day of Week:", ScheduleItem.DAYS)
        subject = get_string_input("Subject / Course Name")
        start_time = get_string_input("Start Time (e.g., 09:00 AM)")
        end_time = get_string_input("End Time (e.g., 10:00 AM)")
        room = get_string_input("Room / Venue", required=False, default="Online/TBD")
        instructor = get_string_input("Professor / Instructor", required=False, default="N/A")

        new_item = ScheduleItem(
            item_id=self._next_id(),
            day=day,
            subject=subject,
            start_time=start_time,
            end_time=end_time,
            room=room,
            instructor=instructor,
        )
        self.items.append(new_item)
        self.save()
        StorageManager.log_activity(f"Added timetable class '{subject}' on {day}")
        print("\n[+] Class timetable entry added successfully!")

    def view_schedule(self, filter_day: str = None):
        print_subbanner("Weekly Class Timetable" if not filter_day else f"Timetable for {filter_day}")
        if not self.items:
            print("No class schedule records found.")
            return

        # Sort using lambda: by day order index, then start_time
        day_order = {day: idx for idx, day in enumerate(ScheduleItem.DAYS)}
        filtered = [it for it in self.items if filter_day is None or it.day.lower() == filter_day.lower()]
        filtered.sort(key=lambda x: (day_order.get(x.day, 99), x.start_time))

        if not filtered:
            print(f"No classes scheduled for {filter_day}.")
            return

        print(f"{'ID':<4} | {'Day':<10} | {'Time':<18} | {'Subject':<22} | {'Room':<10} | {'Instructor'}")
        print("-" * 80)
        for it in filtered:
            time_slot = f"{it.start_time} - {it.end_time}"
            print(f"{it.item_id:<4} | {it.day:<10} | {time_slot:<18} | {it.subject[:20]:<22} | {it.room[:8]:<10} | {it.instructor}")

    def update_schedule(self):
        self.view_schedule()
        if not self.items:
            return

        item_id = get_int_input("\nEnter Class ID to update")
        target = next((it for it in self.items if it.item_id == item_id), None)
        if not target:
            print(f"[!] Class with ID {item_id} not found.")
            return

        print(f"\nEditing Class ID {item_id} (Leave blank to keep current value):")
        new_day = get_choice(f"Day (Current: {target.day})", ScheduleItem.DAYS)
        new_subj = get_string_input("Subject", default=target.subject)
        new_start = get_string_input("Start Time", default=target.start_time)
        new_end = get_string_input("End Time", default=target.end_time)
        new_room = get_string_input("Room", default=target.room)
        new_inst = get_string_input("Instructor", default=target.instructor)

        target.day = new_day
        target.subject = new_subj
        target.start_time = new_start
        target.end_time = new_end
        target.room = new_room
        target.instructor = new_inst

        self.save()
        StorageManager.log_activity(f"Updated timetable class ID {item_id}")
        print("\n[+] Class timetable updated successfully!")

    def delete_schedule(self):
        self.view_schedule()
        if not self.items:
            return

        item_id = get_int_input("\nEnter Class ID to delete")
        initial_len = len(self.items)
        self.items = [it for it in self.items if it.item_id != item_id]

        if len(self.items) < initial_len:
            self.save()
            StorageManager.log_activity(f"Deleted timetable class ID {item_id}")
            print("\n[+] Class timetable entry deleted successfully!")
        else:
            print(f"[!] Class with ID {item_id} not found.")

    def run_menu(self):
        while True:
            print_banner("Class Schedule & Timetable")
            print("1. View Complete Weekly Timetable")
            print("2. View Schedule for a Specific Day")
            print("3. Add New Class Entry")
            print("4. Update Existing Class Entry")
            print("5. Delete Class Entry")
            print("0. Back to Main Menu")

            choice = get_string_input("Select an option", required=True)
            if choice == "1":
                self.view_schedule()
                pause_prompt()
            elif choice == "2":
                day = get_choice("Choose day to view:", ScheduleItem.DAYS)
                self.view_schedule(filter_day=day)
                pause_prompt()
            elif choice == "3":
                self.add_schedule()
                pause_prompt()
            elif choice == "4":
                self.update_schedule()
                pause_prompt()
            elif choice == "5":
                self.delete_schedule()
                pause_prompt()
            elif choice == "0":
                break
            else:
                print("[!] Invalid option. Please try again.")
