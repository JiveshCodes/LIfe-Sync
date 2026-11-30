"""
Quick Notes & Brain-Dump Scratchpad module for LifeSync.
Stores spontaneous ideas, study snippets, links, quotes, and clipboard items.
"""

from datetime import datetime
from models.entities import NoteItem
from modules.storage import StorageManager
from modules.helpers import (
    print_banner,
    print_subbanner,
    get_string_input,
    get_int_input,
    get_choice,
    pause_prompt,
)


class NotesManager:
    """Handles personal quick notes, study snippets, and pinned scratchpads."""

    FILE_NAME = "notes.json"

    def __init__(self):
        self.notes = []
        self.load()

    def load(self):
        data = StorageManager.load_json(self.FILE_NAME, default_data=[])
        self.notes = [NoteItem.from_dict(d) for d in data]

    def save(self):
        StorageManager.save_json(self.FILE_NAME, [n.to_dict() for n in self.notes])

    def _next_id(self) -> int:
        return max([n.item_id for n in self.notes], default=0) + 1

    def add_note(self):
        print_subbanner("Create Quick Note / Idea")
        title = get_string_input("Note Title / Summary")
        category = get_choice("Category:", NoteItem.CATEGORIES)
        print("\nEnter note content (multi-line or paragraphs):")
        content = get_string_input("Content")
        pin_choice = get_string_input("Pin this note to the top? (y/n)", required=False, default="n").lower()
        is_pinned = pin_choice in ["y", "yes"]

        note = NoteItem(
            item_id=self._next_id(),
            title=title,
            content=content,
            category=category,
            is_pinned=is_pinned,
            updated_at=datetime.now().strftime("%Y-%m-%d %H:%M"),
        )
        self.notes.append(note)
        self.save()
        StorageManager.log_activity(f"Notes: Created '{title}' in {category}")
        print("\n[+] Note saved successfully!")

    def view_notes(self, filter_cat: str = None, keyword: str = None):
        print_subbanner("Personal Notes & Scratchpad")
        if not self.notes:
            print("No notes recorded yet. Jot down your first thought!")
            return

        # Sort: Pinned notes first, then updated_at descending
        sorted_notes = sorted(self.notes, key=lambda n: (not n.is_pinned, n.updated_at), reverse=False)

        if filter_cat and filter_cat != "All":
            sorted_notes = [n for n in sorted_notes if n.category.lower() == filter_cat.lower()]

        if keyword:
            kw = keyword.lower()
            sorted_notes = [n for n in sorted_notes if kw in n.title.lower() or kw in n.content.lower()]

        if not sorted_notes:
            print("No matching notes found.")
            return

        for n in sorted_notes:
            pin_icon = "📌 [PINNED]" if n.is_pinned else ""
            print(f"\n[{n.item_id}] {pin_icon} {n.title} ({n.category}) — {n.updated_at}")
            print("-" * 65)
            print(f"{n.content}")
            print("-" * 65)

    def toggle_pin(self):
        self.view_notes()
        if not self.notes:
            return
        nid = get_int_input("\nEnter Note ID to pin/unpin")
        target = next((n for n in self.notes if n.item_id == nid), None)
        if not target:
            print(f"[!] Note ID {nid} not found.")
            return
        target.is_pinned = not target.is_pinned
        state_str = "pinned to top" if target.is_pinned else "unpinned"
        self.save()
        print(f"\n[+] Note '{target.title}' is now {state_str}!")

    def delete_note(self):
        self.view_notes()
        if not self.notes:
            return
        nid = get_int_input("\nEnter Note ID to delete")
        init_len = len(self.notes)
        self.notes = [n for n in self.notes if n.item_id != nid]
        if len(self.notes) < init_len:
            self.save()
            StorageManager.log_activity(f"Deleted note ID {nid}")
            print("\n[+] Note deleted successfully!")
        else:
            print(f"[!] Note ID {nid} not found.")

    def run_menu(self):
        while True:
            print_banner("Quick Notes & Brain-Dump Scratchpad")
            print("1. View All Notes (Pinned First)")
            print("2. Add New Note")
            print("3. Filter Notes by Category")
            print("4. Search Notes by Keyword")
            print("5. Pin / Unpin Note")
            print("6. Delete Note")
            print("0. Back to Main Menu")

            choice = get_string_input("Select an option", required=True)
            if choice == "1":
                self.view_notes()
                pause_prompt()
            elif choice == "2":
                self.add_note()
                pause_prompt()
            elif choice == "3":
                cat = get_choice("Select category:", ["All"] + NoteItem.CATEGORIES)
                self.view_notes(filter_cat=cat)
                pause_prompt()
            elif choice == "4":
                kw = get_string_input("Enter search word")
                self.view_notes(keyword=kw)
                pause_prompt()
            elif choice == "5":
                self.toggle_pin()
                pause_prompt()
            elif choice == "6":
                self.delete_note()
                pause_prompt()
            elif choice == "0":
                break
            else:
                print("[!] Invalid option. Please choose 0 to 6.")
