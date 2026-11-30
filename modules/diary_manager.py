"""
Personal Diary & Reflection Journal module for LifeSync.
Handles daily diary writing, mood tracking, gratitude prompts, and memory flashbacks.
"""

from datetime import datetime, timedelta
from models.entities import DiaryEntry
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


class DiaryManager:
    """Manages personal daily journal entries, reflections, and mood analysis."""

    FILE_NAME = "diary.json"

    def __init__(self):
        self.entries = []
        self.load()

    def load(self):
        data = StorageManager.load_json(self.FILE_NAME, default_data=[])
        self.entries = [DiaryEntry.from_dict(d) for d in data]

    def save(self):
        StorageManager.save_json(self.FILE_NAME, [e.to_dict() for e in self.entries])

    def _next_id(self) -> int:
        return max([e.item_id for e in self.entries], default=0) + 1

    def add_entry(self):
        print_subbanner("Write in Personal Diary")
        entry_date = get_date_input("Entry Date", default_today=True)
        title = get_string_input("Diary Title / Topic (e.g., A Productive Python Day)")
        print("\nHow did you feel today? Choose your mood:")
        mood_keys = list(DiaryEntry.MOODS.keys())
        mood_options = [f"{k} {DiaryEntry.MOODS[k]}" for k in mood_keys]
        mood_choice = get_choice("Select Mood:", mood_options)
        selected_mood = mood_choice.split()[0]
        # Match back to mood key
        for k in mood_keys:
            if k.startswith(selected_mood):
                selected_mood = k
                break

        print("\nWrite your diary entry / reflections (type your text below):")
        content = get_string_input("Journal Content")

        gratitude = get_string_input(
            "What is one thing you are grateful for today? (Optional)",
            required=False,
            default="",
        )

        tags_input = get_string_input("Tags (comma separated, e.g. python, friends, health)", required=False, default="")
        tags = [t.strip() for t in tags_input.split(",") if t.strip()]

        entry = DiaryEntry(
            item_id=self._next_id(),
            entry_date=entry_date,
            title=title,
            content=content,
            mood=selected_mood,
            gratitude=gratitude,
            tags=tags,
        )
        self.entries.append(entry)
        self.save()
        StorageManager.log_activity(f"Diary: Wrote entry '{title}' [{selected_mood}]")
        print("\n[+] Diary entry safely recorded in your personal journal!")

    def view_entries(self, filter_keyword: str = None):
        print_subbanner("Personal Journal Entries")
        if not self.entries:
            print("Your diary is empty. Start by writing your first reflection today!")
            return

        sorted_entries = sorted(self.entries, key=lambda x: x.entry_date, reverse=True)
        if filter_keyword:
            kw = filter_keyword.lower()
            sorted_entries = [
                e for e in sorted_entries
                if kw in e.title.lower() or kw in e.content.lower() or any(kw in t.lower() for t in e.tags)
            ]
            if not sorted_entries:
                print(f"No journal entries found matching '{filter_keyword}'.")
                return

        for e in sorted_entries:
            tags_str = f" #{' #'.join(e.tags)}" if e.tags else ""
            print(f"\n[{e.item_id}] 📅 {e.entry_date} | {e.mood} {e.mood_emoji} — {e.title}{tags_str}")
            print("-" * 65)
            print(f"{e.content}")
            if e.gratitude:
                print(f"✨ Grateful for: {e.gratitude}")
            print("-" * 65)

    def get_flashback(self):
        """Looks for a diary entry written exactly 7, 30, or 365 days ago."""
        if not self.entries:
            return None
        today = datetime.today().date()
        flashback_deltas = [7, 14, 30, 365]
        for delta in flashback_deltas:
            target_date = (today - timedelta(days=delta)).strftime("%Y-%m-%d")
            match = next((e for e in self.entries if e.entry_date == target_date), None)
            if match:
                return (delta, match)
        return None

    def delete_entry(self):
        self.view_entries()
        if not self.entries:
            return
        eid = get_int_input("\nEnter Diary Entry ID to delete")
        init_len = len(self.entries)
        self.entries = [e for e in self.entries if e.item_id != eid]
        if len(self.entries) < init_len:
            self.save()
            StorageManager.log_activity(f"Deleted diary entry ID {eid}")
            print("\n[+] Diary entry deleted.")
        else:
            print(f"[!] Diary entry ID {eid} not found.")

    def run_menu(self):
        while True:
            # Check for memory flashback
            fb = self.get_flashback()
            if fb:
                days_ago, entry = fb
                print(f"\n💡 FLASHBACK ({days_ago} days ago on {entry.entry_date}):")
                print(f"   '{entry.title}' [{entry.mood} {entry.mood_emoji}]")

            print_banner("Personal Diary & Reflection Journal")
            print("1. Write New Diary Entry")
            print("2. Read All Journal Entries (Newest First)")
            print("3. Search Diary by Keyword / Tag")
            print("4. Delete Diary Entry")
            print("0. Back to Main Menu")

            choice = get_string_input("Select an option", required=True)
            if choice == "1":
                self.add_entry()
                pause_prompt()
            elif choice == "2":
                self.view_entries()
                pause_prompt()
            elif choice == "3":
                kw = get_string_input("Enter search keyword or tag")
                self.view_entries(filter_keyword=kw)
                pause_prompt()
            elif choice == "4":
                self.delete_entry()
                pause_prompt()
            elif choice == "0":
                break
            else:
                print("[!] Invalid option. Please choose 0 to 4.")
