"""
LifeSync – Modern Desktop GUI Edition built with CustomTkinter
Personal Life Management System & Digital Journal

Course: CAP 460 - Basics of Python
Author: Jivesh Gupta (Reg. No: 12410255)
Supervisor: Mrs. Isha Bhatt, Lovely Professional University
"""

import sys
import os
from datetime import datetime, date, timedelta
import tkinter as tk
from tkinter import messagebox

# Ensure project root in path
ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

import customtkinter as ctk

from modules.storage import StorageManager, BACKUP_DIR, REPORTS_DIR
from modules.schedule_manager import ScheduleManager
from modules.study_planner import StudyPlanner
from modules.budget_manager import BudgetManager
from modules.task_manager import TaskManager
from modules.reminder_manager import ReminderGoalManager
from modules.diary_manager import DiaryManager
from modules.notes_manager import NotesManager
from models.entities import (
    ScheduleItem,
    AssignmentItem,
    ExamItem,
    TransactionItem,
    TaskItem,
    ReminderItem,
    GoalItem,
    DiaryEntry,
    NoteItem,
)

# Set global CustomTkinter theme
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class LifeSyncDesktopApp(ctk.CTk):
    """Main CustomTkinter desktop window for LifeSync."""

    def __init__(self):
        super().__init__()

        self.title("LifeSync — Personal Life OS & Journal (Desktop Edition)")
        self.geometry("1160x760")
        self.minsize(1020, 680)

        # Initialize Data Managers
        self.reload_all_managers()

        # Build Main Layout (Sidebar + Content Frame)
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)

        self._build_sidebar()
        self._build_content_area()

        # Show default view: Dashboard
        self.show_view("dashboard")

    def reload_all_managers(self):
        """Reloads all manager instances from local persistence."""
        self.schedule_mgr = ScheduleManager()
        self.study_mgr = StudyPlanner()
        self.budget_mgr = BudgetManager()
        self.task_mgr = TaskManager()
        self.reminder_mgr = ReminderGoalManager()
        self.diary_mgr = DiaryManager()
        self.notes_mgr = NotesManager()

    # ──────────────────────── SIDEBAR ────────────────────────
    def _build_sidebar(self):
        self.sidebar_frame = ctk.CTkFrame(self, width=230, corner_radius=0)
        self.sidebar_frame.grid(row=0, column=0, sticky="nsew")
        self.sidebar_frame.grid_rowconfigure(11, weight=1)

        # Brand Header
        self.logo_label = ctk.CTkLabel(
            self.sidebar_frame,
            text="⚡ LifeSync",
            font=ctk.CTkFont(size=22, weight="bold"),
            text_color="#38bdf8",
        )
        self.logo_label.grid(row=0, column=0, padx=20, pady=(20, 2), sticky="w")

        self.sub_label = ctk.CTkLabel(
            self.sidebar_frame,
            text="Personal Life OS • Desktop",
            font=ctk.CTkFont(size=11),
            text_color="#94a3b8",
        )
        self.sub_label.grid(row=1, column=0, padx=20, pady=(0, 16), sticky="w")

        # Nav Buttons
        self.nav_buttons = {}
        nav_items = [
            ("dashboard", "📊 Daily Hub"),
            ("diary", "📖 Personal Diary"),
            ("notes", "💡 Quick Notes"),
            ("tasks", "✅ Task Center"),
            ("reminders", "🔔 Reminders & Goals"),
            ("schedule", "📅 Class Timetable"),
            ("budget", "💰 Pocket Budget"),
            ("vault", "📂 Data Vault & Backups"),
        ]

        for idx, (view_id, label) in enumerate(nav_items, start=2):
            btn = ctk.CTkButton(
                self.sidebar_frame,
                text=label,
                font=ctk.CTkFont(size=13, weight="bold"),
                anchor="w",
                height=36,
                fg_color="transparent",
                text_color="#e2e8f0",
                hover_color="#1e293b",
                command=lambda v=view_id: self.show_view(v),
            )
            btn.grid(row=idx, column=0, padx=12, pady=2, sticky="ew")
            self.nav_buttons[view_id] = btn

        # Bottom Profile & Theme toggle
        self.theme_label = ctk.CTkLabel(self.sidebar_frame, text="Appearance Theme:", font=ctk.CTkFont(size=11))
        self.theme_label.grid(row=12, column=0, padx=20, pady=(10, 0), sticky="w")

        self.theme_menu = ctk.CTkOptionMenu(
            self.sidebar_frame,
            values=["Dark", "Light", "System"],
            command=self.change_theme,
            height=28,
        )
        self.theme_menu.grid(row=13, column=0, padx=20, pady=(4, 16), sticky="ew")

    def change_theme(self, new_theme: str):
        ctk.set_appearance_mode(new_theme.lower())

    # ──────────────────────── CONTENT AREA ────────────────────────
    def _build_content_area(self):
        self.main_container = ctk.CTkFrame(self, fg_color="transparent")
        self.main_container.grid(row=0, column=1, sticky="nsew", padx=20, pady=20)
        self.main_container.grid_rowconfigure(0, weight=1)
        self.main_container.grid_columnconfigure(0, weight=1)

    def _clear_main_container(self):
        for widget in self.main_container.winfo_children():
            widget.destroy()

    def show_view(self, view_id: str):
        # Update active sidebar button highlight
        for vid, btn in self.nav_buttons.items():
            if vid == view_id:
                btn.configure(fg_color="#0284c7", text_color="#ffffff")
            else:
                btn.configure(fg_color="transparent", text_color="#e2e8f0")

        self._clear_main_container()

        if view_id == "dashboard":
            self._render_dashboard()
        elif view_id == "diary":
            self._render_diary()
        elif view_id == "notes":
            self._render_notes()
        elif view_id == "tasks":
            self._render_tasks()
        elif view_id == "reminders":
            self._render_reminders()
        elif view_id == "schedule":
            self._render_schedule()
        elif view_id == "budget":
            self._render_budget()
        elif view_id == "vault":
            self._render_vault()

    # ══════════════════════ VIEW: DASHBOARD ══════════════════════
    def _render_dashboard(self):
        scroll = ctk.CTkScrollableFrame(self.main_container, fg_color="transparent")
        scroll.grid(row=0, column=0, sticky="nsew")
        scroll.grid_columnconfigure((0, 1, 2, 3), weight=1)

        # Header Title
        today_str = date.today().strftime("%A, %d %B %Y")
        title = ctk.CTkLabel(
            scroll,
            text=f"Welcome back, Jivesh 👋",
            font=ctk.CTkFont(size=24, weight="bold"),
            anchor="w",
        )
        title.grid(row=0, column=0, columnspan=4, sticky="w", pady=(0, 2))

        sub = ctk.CTkLabel(
            scroll,
            text=f"Today is {today_str} • System is active and running locally",
            font=ctk.CTkFont(size=12),
            text_color="#94a3b8",
            anchor="w",
        )
        sub.grid(row=1, column=0, columnspan=4, sticky="w", pady=(0, 16))

        # 4 KPI Summary Cards
        open_tasks = sum(1 for t in self.task_mgr.tasks if not t.completed)
        inc, exp, bal = self.budget_mgr.calculate_balance()
        pinned_n = sum(1 for n in self.notes_mgr.notes if n.is_pinned)

        cards = [
            ("OPEN TASKS", str(open_tasks), f"{len(self.task_mgr.tasks)} total items", "#38bdf8"),
            ("DIARY ENTRIES", str(len(self.diary_mgr.entries)), "Logged reflections", "#a855f7"),
            ("PINNED NOTES", str(pinned_n), f"{len(self.notes_mgr.notes)} quick ideas", "#f59e0b"),
            ("POCKET BALANCE", f"₹{bal:,.0f}", f"+₹{inc:,.0f} | -₹{exp:,.0f}", "#4ade80" if bal >= 0 else "#f87171"),
        ]

        for col, (label, val, foot, color) in enumerate(cards):
            card = ctk.CTkFrame(scroll, corner_radius=12)
            card.grid(row=2, column=col, padx=6, pady=6, sticky="ew")

            ctk.CTkLabel(card, text=label, font=ctk.CTkFont(size=11, weight="bold"), text_color="#94a3b8").pack(anchor="w", padx=14, pady=(12, 0))
            ctk.CTkLabel(card, text=val, font=ctk.CTkFont(size=24, weight="bold"), text_color=color).pack(anchor="w", padx=14, pady=2)
            ctk.CTkLabel(card, text=foot, font=ctk.CTkFont(size=10), text_color="#64748b").pack(anchor="w", padx=14, pady=(0, 12))

        # Memory Flashback (if found)
        fb = self.diary_mgr.get_flashback()
        row_offset = 3
        if fb:
            days_ago, entry = fb
            fb_frame = ctk.CTkFrame(scroll, corner_radius=12, fg_color="#1e1b4b")
            fb_frame.grid(row=row_offset, column=0, columnspan=4, padx=6, pady=8, sticky="ew")
            ctk.CTkLabel(
                fb_frame,
                text=f"💡 Memory Flashback ({days_ago} days ago on {entry.entry_date})",
                font=ctk.CTkFont(size=12, weight="bold"),
                text_color="#c084fc",
            ).pack(anchor="w", padx=14, pady=(8, 2))
            ctk.CTkLabel(
                fb_frame,
                text=f"\"{entry.title}\" — Felt {entry.mood} {entry.mood_emoji}: {entry.content[:150]}...",
                font=ctk.CTkFont(size=11),
                text_color="#e2e8f0",
            ).pack(anchor="w", padx=14, pady=(0, 8))
            row_offset += 1

        # Quick Add Row
        quick_frame = ctk.CTkFrame(scroll, corner_radius=12)
        quick_frame.grid(row=row_offset, column=0, columnspan=4, padx=6, pady=10, sticky="ew")

        ctk.CTkLabel(quick_frame, text="⚡ Fast Task Capture:", font=ctk.CTkFont(size=13, weight="bold")).pack(side="left", padx=14, pady=10)
        task_entry = ctk.CTkEntry(quick_frame, placeholder_text="What do you want to accomplish today?", width=420)
        task_entry.pack(side="left", padx=8, pady=10, fill="x", expand=True)

        prio_select = ctk.CTkOptionMenu(quick_frame, values=["High", "Medium", "Low"], width=100)
        prio_select.set("Medium")
        prio_select.pack(side="left", padx=8, pady=10)

        def add_quick_task():
            t = task_entry.get().strip()
            if t:
                self.task_mgr.tasks.append(
                    TaskItem(self.task_mgr._next_id(), t, prio_select.get(), False, str(date.today()))
                )
                self.task_mgr.save()
                task_entry.delete(0, "end")
                self.show_view("dashboard")

        ctk.CTkButton(quick_frame, text="Add Task", command=add_quick_task, width=90, fg_color="#0284c7").pack(side="left", padx=14, pady=10)

        # 2 Column Split: Focus Tasks & Latest Diary
        left_frame = ctk.CTkFrame(scroll, corner_radius=12)
        left_frame.grid(row=row_offset + 1, column=0, columnspan=2, padx=6, pady=8, sticky="nsew")

        ctk.CTkLabel(left_frame, text="🎯 Top Priority Tasks", font=ctk.CTkFont(size=14, weight="bold"), text_color="#38bdf8").pack(anchor="w", padx=14, pady=(12, 6))

        pending = [t for t in self.task_mgr.tasks if not t.completed]
        if not pending:
            ctk.CTkLabel(left_frame, text="🎉 No open tasks! You're caught up.", text_color="#94a3b8").pack(anchor="w", padx=14, pady=10)
        else:
            for t in pending[:5]:
                t_row = ctk.CTkFrame(left_frame, fg_color="transparent")
                t_row.pack(fill="x", padx=14, pady=3)

                def make_done(task=t):
                    task.completed = True
                    self.task_mgr.save()
                    self.show_view("dashboard")

                chk = ctk.CTkButton(t_row, text="✔", width=28, height=24, fg_color="#10b981", hover_color="#059669", command=make_done)
                chk.pack(side="left", padx=(0, 8))

                due_txt = f"[{t.due_date}] " if t.due_date else ""
                ctk.CTkLabel(t_row, text=f"{due_txt}{t.title} ({t.priority})", font=ctk.CTkFont(size=12)).pack(side="left")

        # Right frame: Latest Diary
        right_frame = ctk.CTkFrame(scroll, corner_radius=12)
        right_frame.grid(row=row_offset + 1, column=2, columnspan=2, padx=6, pady=8, sticky="nsew")

        ctk.CTkLabel(right_frame, text="📖 Latest Journal Thought", font=ctk.CTkFont(size=14, weight="bold"), text_color="#a855f7").pack(anchor="w", padx=14, pady=(12, 6))

        if not self.diary_mgr.entries:
            ctk.CTkLabel(right_frame, text="No journal entries yet. Go to Personal Diary to write one!", text_color="#94a3b8").pack(anchor="w", padx=14, pady=10)
        else:
            latest = sorted(self.diary_mgr.entries, key=lambda x: x.entry_date, reverse=True)[0]
            ctk.CTkLabel(right_frame, text=f"{latest.entry_date} • {latest.title}", font=ctk.CTkFont(size=13, weight="bold"), text_color="#f8fafc").pack(anchor="w", padx=14, pady=(4, 2))
            ctk.CTkLabel(right_frame, text=f"Mood: {latest.mood} {latest.mood_emoji}", font=ctk.CTkFont(size=11), text_color="#38bdf8").pack(anchor="w", padx=14, pady=(0, 6))
            ctk.CTkLabel(right_frame, text=f'"{latest.content[:180]}..."', font=ctk.CTkFont(size=11), text_color="#cbd5e1", wraplength=380, justify="left").pack(anchor="w", padx=14, pady=(0, 14))

    # ══════════════════════ VIEW: PERSONAL DIARY ══════════════════════
    def _render_diary(self):
        container = ctk.CTkFrame(self.main_container, fg_color="transparent")
        container.grid(row=0, column=0, sticky="nsew")
        container.grid_rowconfigure(1, weight=1)
        container.grid_columnconfigure(0, weight=4)
        container.grid_columnconfigure(1, weight=5)

        ctk.CTkLabel(container, text="📖 Personal Diary & Mood Log", font=ctk.CTkFont(size=20, weight="bold")).grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 14))

        # Left Column: Compose
        compose_box = ctk.CTkFrame(container, corner_radius=12)
        compose_box.grid(row=1, column=0, sticky="nsew", padx=(0, 10))

        ctk.CTkLabel(compose_box, text="✍️ Write Today's Reflection", font=ctk.CTkFont(size=14, weight="bold"), text_color="#38bdf8").pack(anchor="w", padx=16, pady=(14, 8))

        ctk.CTkLabel(compose_box, text="Entry Title:").pack(anchor="w", padx=16)
        title_entry = ctk.CTkEntry(compose_box, placeholder_text="e.g. Completed Python desktop GUI")
        title_entry.pack(fill="x", padx=16, pady=(0, 8))

        ctk.CTkLabel(compose_box, text="How was your mood today?").pack(anchor="w", padx=16)
        mood_opts = list(DiaryEntry.MOODS.keys())
        mood_select = ctk.CTkOptionMenu(compose_box, values=mood_opts)
        mood_select.set("Productive")
        mood_select.pack(fill="x", padx=16, pady=(0, 8))

        ctk.CTkLabel(compose_box, text="🏷️ Tags (comma separated, e.g. college, study, friends):").pack(anchor="w", padx=16)
        tags_entry = ctk.CTkEntry(compose_box, placeholder_text="e.g. college, python, project")
        tags_entry.pack(fill="x", padx=16, pady=(0, 8))

        ctk.CTkLabel(compose_box, text="Journal Story & Thoughts:").pack(anchor="w", padx=16)
        content_txt = ctk.CTkTextbox(compose_box, height=140)
        content_txt.pack(fill="both", expand=True, padx=16, pady=(0, 8))

        ctk.CTkLabel(compose_box, text="✨ What are you grateful for today? (Optional):").pack(anchor="w", padx=16)
        grat_entry = ctk.CTkEntry(compose_box, placeholder_text="e.g. Good family, productive learning")
        grat_entry.pack(fill="x", padx=16, pady=(0, 12))

        def save_diary():
            t = title_entry.get().strip()
            c = content_txt.get("0.0", "end").strip()
            if not t or not c:
                messagebox.showwarning("Incomplete", "Please enter both Title and Content.")
                return
            raw_tags = tags_entry.get().strip()
            parsed_tags = [x.strip() for x in raw_tags.split(",") if x.strip()]
            new_e = DiaryEntry(
                item_id=self.diary_mgr._next_id(),
                entry_date=str(date.today()),
                title=t,
                content=c,
                mood=mood_select.get(),
                gratitude=grat_entry.get().strip(),
                tags=parsed_tags,
            )
            self.diary_mgr.entries.append(new_e)
            self.diary_mgr.save()
            StorageManager.log_activity(f"Diary: Saved entry '{t}'")
            messagebox.showinfo("Saved", "Diary entry safely saved to local records!")
            self.show_view("diary")

        ctk.CTkButton(compose_box, text="💾 Save Diary Entry", command=save_diary, fg_color="#0284c7").pack(fill="x", padx=16, pady=(0, 16))

        # Right Column: Read entries
        read_box = ctk.CTkScrollableFrame(container, corner_radius=12)
        read_box.grid(row=1, column=1, sticky="nsew", padx=(10, 0))

        ctk.CTkLabel(read_box, text="📜 Past Reflections", font=ctk.CTkFont(size=14, weight="bold"), text_color="#a855f7").pack(anchor="w", padx=10, pady=(10, 6))

        if not self.diary_mgr.entries:
            ctk.CTkLabel(read_box, text="No diary entries yet.", text_color="#94a3b8").pack(padx=10, pady=20)
        else:
            for e in sorted(self.diary_mgr.entries, key=lambda x: x.entry_date, reverse=True):
                card = ctk.CTkFrame(read_box, corner_radius=8, fg_color="#1e293b")
                card.pack(fill="x", padx=6, pady=6)

                tags_txt = f"  •  {' '.join(['#' + tg for tg in e.tags])}" if e.tags else ""
                header = ctk.CTkLabel(
                    card,
                    text=f"📅 {e.entry_date} • {e.mood} {e.mood_emoji}\n{e.title}{tags_txt}",
                    font=ctk.CTkFont(size=12, weight="bold"),
                    anchor="w",
                    justify="left",
                )
                header.pack(anchor="w", padx=10, pady=(8, 4))

                body = ctk.CTkLabel(card, text=e.content, font=ctk.CTkFont(size=11), text_color="#cbd5e1", wraplength=420, justify="left")
                body.pack(anchor="w", padx=10, pady=(0, 6))

                if e.gratitude:
                    ctk.CTkLabel(card, text=f"✨ Grateful: {e.gratitude}", font=ctk.CTkFont(size=10), text_color="#38bdf8", justify="left").pack(anchor="w", padx=10, pady=(0, 6))

                def del_e(eid=e.item_id):
                    self.diary_mgr.entries = [x for x in self.diary_mgr.entries if x.item_id != eid]
                    self.diary_mgr.save()
                    StorageManager.log_activity(f"Diary: Deleted entry ID {eid}")
                    self.show_view("diary")

                ctk.CTkButton(card, text="Delete Entry", width=90, height=22, fg_color="#ef4444", hover_color="#dc2626", command=del_e).pack(anchor="e", padx=10, pady=(0, 8))

    # ══════════════════════ VIEW: QUICK NOTES ══════════════════════
    def _render_notes(self):
        container = ctk.CTkFrame(self.main_container, fg_color="transparent")
        container.grid(row=0, column=0, sticky="nsew")
        container.grid_rowconfigure(1, weight=1)
        container.grid_columnconfigure(0, weight=4)
        container.grid_columnconfigure(1, weight=5)

        ctk.CTkLabel(container, text="💡 Quick Notes & Idea Scratchpad", font=ctk.CTkFont(size=20, weight="bold")).grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 14))

        # Add Note Frame
        left_add = ctk.CTkFrame(container, corner_radius=12)
        left_add.grid(row=1, column=0, sticky="nsew", padx=(0, 10))

        ctk.CTkLabel(left_add, text="➕ Create Note", font=ctk.CTkFont(size=14, weight="bold"), text_color="#f59e0b").pack(anchor="w", padx=16, pady=(14, 8))

        ctk.CTkLabel(left_add, text="Title:").pack(anchor="w", padx=16)
        n_title = ctk.CTkEntry(left_add, placeholder_text="e.g. Important formula / Article link")
        n_title.pack(fill="x", padx=16, pady=(0, 10))

        ctk.CTkLabel(left_add, text="Category:").pack(anchor="w", padx=16)
        n_cat = ctk.CTkOptionMenu(left_add, values=NoteItem.CATEGORIES)
        n_cat.pack(fill="x", padx=16, pady=(0, 10))

        ctk.CTkLabel(left_add, text="Note Content:").pack(anchor="w", padx=16)
        n_cnt = ctk.CTkTextbox(left_add, height=180)
        n_cnt.pack(fill="both", expand=True, padx=16, pady=(0, 10))

        pin_var = tk.BooleanVar(value=False)
        ctk.CTkCheckBox(left_add, text="Pin note to top of list", variable=pin_var).pack(anchor="w", padx=16, pady=(0, 14))

        def save_note():
            t = n_title.get().strip()
            c = n_cnt.get("0.0", "end").strip()
            if not t or not c:
                messagebox.showwarning("Empty", "Title and Content cannot be empty.")
                return
            new_note = NoteItem(
                item_id=self.notes_mgr._next_id(),
                title=t,
                content=c,
                category=n_cat.get(),
                is_pinned=pin_var.get(),
            )
            self.notes_mgr.notes.append(new_note)
            self.notes_mgr.save()
            StorageManager.log_activity(f"Notes: Saved note '{t}'")
            self.show_view("notes")

        ctk.CTkButton(left_add, text="💾 Save Note", command=save_note, fg_color="#f59e0b", hover_color="#d97706").pack(fill="x", padx=16, pady=(0, 16))

        # View Notes List
        right_list = ctk.CTkScrollableFrame(container, corner_radius=12)
        right_list.grid(row=1, column=1, sticky="nsew", padx=(10, 0))

        ctk.CTkLabel(right_list, text="📋 Saved Notes", font=ctk.CTkFont(size=14, weight="bold"), text_color="#38bdf8").pack(anchor="w", padx=10, pady=(10, 6))

        if not self.notes_mgr.notes:
            ctk.CTkLabel(right_list, text="No notes saved yet.", text_color="#94a3b8").pack(padx=10, pady=20)
        else:
            sorted_notes = sorted(self.notes_mgr.notes, key=lambda x: (not x.is_pinned, x.updated_at), reverse=False)
            for note in sorted_notes:
                card = ctk.CTkFrame(right_list, corner_radius=8, fg_color="#1c2638" if note.is_pinned else "#1e293b")
                card.pack(fill="x", padx=6, pady=6)

                pin_str = "📌 PINNED • " if note.is_pinned else ""
                ctk.CTkLabel(card, text=f"{pin_str}{note.title} ({note.category})", font=ctk.CTkFont(size=12, weight="bold"), text_color="#f59e0b" if note.is_pinned else "#f8fafc", anchor="w").pack(anchor="w", padx=10, pady=(8, 2))
                ctk.CTkLabel(card, text=note.content, font=ctk.CTkFont(size=11), text_color="#cbd5e1", wraplength=420, justify="left").pack(anchor="w", padx=10, pady=(0, 6))

                btn_row = ctk.CTkFrame(card, fg_color="transparent")
                btn_row.pack(anchor="e", padx=10, pady=(0, 8))

                def toggle_pin(nid=note.item_id):
                    for n in self.notes_mgr.notes:
                        if n.item_id == nid:
                            n.is_pinned = not n.is_pinned
                    self.notes_mgr.save()
                    self.show_view("notes")

                def del_note(nid=note.item_id):
                    self.notes_mgr.notes = [x for x in self.notes_mgr.notes if x.item_id != nid]
                    self.notes_mgr.save()
                    StorageManager.log_activity(f"Notes: Deleted note ID {nid}")
                    self.show_view("notes")

                pin_btn_txt = "Unpin" if note.is_pinned else "Pin"
                ctk.CTkButton(btn_row, text=pin_btn_txt, width=60, height=20, command=toggle_pin).pack(side="left", padx=4)
                ctk.CTkButton(btn_row, text="Delete", width=60, height=20, fg_color="#ef4444", hover_color="#dc2626", command=del_note).pack(side="left", padx=4)

    # ══════════════════════ VIEW: TASKS ══════════════════════
    def _render_tasks(self):
        container = ctk.CTkFrame(self.main_container, fg_color="transparent")
        container.grid(row=0, column=0, sticky="nsew")
        container.grid_rowconfigure(1, weight=1)
        container.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(container, text="✅ Task Command Center", font=ctk.CTkFont(size=20, weight="bold")).grid(row=0, column=0, sticky="w", pady=(0, 10))

        scroll = ctk.CTkScrollableFrame(container, corner_radius=12)
        scroll.grid(row=1, column=0, sticky="nsew")

        # Add task bar with Due Date input
        add_bar = ctk.CTkFrame(scroll, corner_radius=10)
        add_bar.pack(fill="x", padx=10, pady=(6, 14))

        ctk.CTkLabel(add_bar, text="Task:", font=ctk.CTkFont(size=12, weight="bold")).pack(side="left", padx=(10, 4), pady=8)
        task_inp = ctk.CTkEntry(add_bar, placeholder_text="Enter new task description...", width=320)
        task_inp.pack(side="left", padx=4, pady=8, fill="x", expand=True)

        ctk.CTkLabel(add_bar, text="Priority:", font=ctk.CTkFont(size=12)).pack(side="left", padx=(6, 2), pady=8)
        prio_dd = ctk.CTkOptionMenu(add_bar, values=["High", "Medium", "Low"], width=95)
        prio_dd.set("Medium")
        prio_dd.pack(side="left", padx=4, pady=8)

        ctk.CTkLabel(add_bar, text="Due Date:", font=ctk.CTkFont(size=12)).pack(side="left", padx=(6, 2), pady=8)
        date_inp = ctk.CTkEntry(add_bar, placeholder_text="YYYY-MM-DD", width=110)
        date_inp.insert(0, str(date.today()))
        date_inp.pack(side="left", padx=4, pady=8)

        def add_task_btn():
            v = task_inp.get().strip()
            d = date_inp.get().strip()
            if v:
                self.task_mgr.tasks.append(
                    TaskItem(self.task_mgr._next_id(), v, prio_dd.get(), False, d)
                )
                self.task_mgr.save()
                StorageManager.log_activity(f"Tasks: Added task '{v}'")
                self.show_view("tasks")

        ctk.CTkButton(add_bar, text="➕ Add Task", command=add_task_btn, fg_color="#10b981", hover_color="#059669", width=95).pack(side="left", padx=10, pady=8)

        if not self.task_mgr.tasks:
            ctk.CTkLabel(scroll, text="No tasks on your board. Add your first task above!", text_color="#94a3b8").pack(pady=20)
        else:
            for t in self.task_mgr.tasks:
                row = ctk.CTkFrame(scroll, corner_radius=8, fg_color="#1e293b")
                row.pack(fill="x", padx=10, pady=4)

                var = tk.BooleanVar(value=t.completed)

                def on_toggle(task=t, v=var):
                    task.completed = v.get()
                    self.task_mgr.save()
                    self.show_view("tasks")

                chk = ctk.CTkCheckBox(row, text="", variable=var, command=on_toggle, width=24)
                chk.pack(side="left", padx=10, pady=8)

                striked = f"~~{t.title}~~" if t.completed else t.title
                due_info = f" • Due: {t.due_date}" if t.due_date else ""
                prio_color = "#ef4444" if t.priority == "High" else ("#f59e0b" if t.priority == "Medium" else "#38bdf8")

                title_lbl = ctk.CTkLabel(
                    row,
                    text=f"{striked}{due_info}",
                    font=ctk.CTkFont(size=13, weight="bold" if not t.completed else "normal"),
                    text_color="#64748b" if t.completed else "#f8fafc",
                )
                title_lbl.pack(side="left", padx=6, pady=8)

                prio_lbl = ctk.CTkLabel(
                    row,
                    text=f"[{t.priority}]",
                    font=ctk.CTkFont(size=11, weight="bold"),
                    text_color=prio_color,
                )
                prio_lbl.pack(side="left", padx=4, pady=8)

                def del_t(tid=t.item_id):
                    self.task_mgr.tasks = [x for x in self.task_mgr.tasks if x.item_id != tid]
                    self.task_mgr.save()
                    StorageManager.log_activity(f"Tasks: Deleted task ID {tid}")
                    self.show_view("tasks")

                ctk.CTkButton(row, text="🗑️", width=30, height=24, fg_color="#ef4444", hover_color="#dc2626", command=del_t).pack(side="right", padx=10, pady=8)

    # ══════════════════════ VIEW: REMINDERS & GOALS ══════════════════════
    def _render_reminders(self):
        container = ctk.CTkFrame(self.main_container, fg_color="transparent")
        container.grid(row=0, column=0, sticky="nsew")
        container.grid_rowconfigure(1, weight=1)
        container.grid_columnconfigure(0, weight=1)
        container.grid_columnconfigure(1, weight=1)

        ctk.CTkLabel(container, text="🔔 Reminders & Personal Goals", font=ctk.CTkFont(size=20, weight="bold")).grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 10))

        # ── Left Column: Date Reminders ──
        left_col = ctk.CTkFrame(container, corner_radius=12)
        left_col.grid(row=1, column=0, sticky="nsew", padx=(0, 10))
        left_col.grid_rowconfigure(2, weight=1)
        left_col.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(left_col, text="📌 Active Date Reminders", font=ctk.CTkFont(size=14, weight="bold"), text_color="#38bdf8").grid(row=0, column=0, sticky="w", padx=14, pady=(12, 6))

        # Add reminder form
        rem_form = ctk.CTkFrame(left_col, fg_color="#1e293b", corner_radius=8)
        rem_form.grid(row=1, column=0, sticky="ew", padx=10, pady=(0, 8))

        ctk.CTkLabel(rem_form, text="Event Title:").pack(anchor="w", padx=10, pady=(8, 2))
        r_title = ctk.CTkEntry(rem_form, placeholder_text="e.g. Project Submission / Fee Due")
        r_title.pack(fill="x", padx=10, pady=(0, 6))

        ctk.CTkLabel(rem_form, text="Event Date (YYYY-MM-DD):").pack(anchor="w", padx=10, pady=(2, 2))
        r_date = ctk.CTkEntry(rem_form, placeholder_text="YYYY-MM-DD")
        r_date.insert(0, str(date.today()))
        r_date.pack(fill="x", padx=10, pady=(0, 6))

        ctk.CTkLabel(rem_form, text="Note / Details:").pack(anchor="w", padx=10, pady=(2, 2))
        r_note = ctk.CTkEntry(rem_form, placeholder_text="e.g. Upload PDF report on LMS")
        r_note.pack(fill="x", padx=10, pady=(0, 8))

        def add_rem():
            t = r_title.get().strip()
            d = r_date.get().strip()
            n = r_note.get().strip()
            if not t or not d:
                messagebox.showwarning("Incomplete", "Please provide Title and Event Date.")
                return
            self.reminder_mgr.reminders.append(
                ReminderItem(self.reminder_mgr._next_reminder_id(), t, d, n)
            )
            self.reminder_mgr.save_reminders()
            StorageManager.log_activity(f"Reminders: Added '{t}' on {d}")
            self.show_view("reminders")

        ctk.CTkButton(rem_form, text="➕ Save Reminder", command=add_rem, fg_color="#0284c7").pack(fill="x", padx=10, pady=(0, 10))

        # Scrollable list of reminders
        rem_scroll = ctk.CTkScrollableFrame(left_col, fg_color="transparent")
        rem_scroll.grid(row=2, column=0, sticky="nsew", padx=6, pady=(0, 10))

        if not self.reminder_mgr.reminders:
            ctk.CTkLabel(rem_scroll, text="No reminders configured.", text_color="#94a3b8").pack(anchor="w", padx=10, pady=10)
        else:
            today = date.today()
            for r in sorted(self.reminder_mgr.reminders, key=lambda x: x.event_date):
                rf = ctk.CTkFrame(rem_scroll, corner_radius=8, fg_color="#1e293b")
                rf.pack(fill="x", padx=6, pady=4)

                try:
                    delta = (datetime.strptime(r.event_date, "%Y-%m-%d").date() - today).days
                    d_txt = "🚨 TODAY!" if delta == 0 else (f"in {delta}d" if delta > 0 else f"{abs(delta)}d ago")
                except Exception:
                    d_txt = "—"

                info_txt = f"{r.title}\n📅 {r.event_date} ({d_txt})"
                if r.note:
                    info_txt += f"\n📝 {r.note}"
                ctk.CTkLabel(rf, text=info_txt, font=ctk.CTkFont(size=11), justify="left", anchor="w").pack(side="left", padx=10, pady=8)

                def del_rem(rid=r.item_id):
                    self.reminder_mgr.reminders = [x for x in self.reminder_mgr.reminders if x.item_id != rid]
                    self.reminder_mgr.save_reminders()
                    StorageManager.log_activity(f"Reminders: Deleted ID {rid}")
                    self.show_view("reminders")

                ctk.CTkButton(rf, text="🗑️", width=30, height=24, fg_color="#ef4444", hover_color="#dc2626", command=del_rem).pack(side="right", padx=10, pady=8)

        # ── Right Column: Personal Goals ──
        right_col = ctk.CTkFrame(container, corner_radius=12)
        right_col.grid(row=1, column=1, sticky="nsew", padx=(10, 0))
        right_col.grid_rowconfigure(2, weight=1)
        right_col.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(right_col, text="🎯 Ambitions & Habit Progress", font=ctk.CTkFont(size=14, weight="bold"), text_color="#a855f7").grid(row=0, column=0, sticky="w", padx=14, pady=(12, 6))

        # Add goal form
        goal_form = ctk.CTkFrame(right_col, fg_color="#1e293b", corner_radius=8)
        goal_form.grid(row=1, column=0, sticky="ew", padx=10, pady=(0, 8))

        ctk.CTkLabel(goal_form, text="Goal / Habit Title:").pack(anchor="w", padx=10, pady=(8, 2))
        g_title = ctk.CTkEntry(goal_form, placeholder_text="e.g. Master Python OOP / Save ₹5000")
        g_title.pack(fill="x", padx=10, pady=(0, 6))

        ctk.CTkLabel(goal_form, text="Target Date (YYYY-MM-DD):").pack(anchor="w", padx=10, pady=(2, 2))
        g_date = ctk.CTkEntry(goal_form, placeholder_text="YYYY-MM-DD")
        g_date.insert(0, (date.today() + timedelta(days=30)).strftime("%Y-%m-%d"))
        g_date.pack(fill="x", padx=10, pady=(0, 6))

        ctk.CTkLabel(goal_form, text="Initial Progress (%):").pack(anchor="w", padx=10, pady=(2, 2))
        g_prog = ctk.CTkEntry(goal_form, placeholder_text="0 - 100")
        g_prog.insert(0, "10")
        g_prog.pack(fill="x", padx=10, pady=(0, 8))

        def add_goal():
            t = g_title.get().strip()
            d = g_date.get().strip()
            p_val = g_prog.get().strip()
            if not t or not d:
                messagebox.showwarning("Incomplete", "Please provide Title and Target Date.")
                return
            try:
                p_int = max(0, min(100, int(p_val)))
            except ValueError:
                p_int = 0
            st = "Completed" if p_int == 100 else "In Progress"
            self.reminder_mgr.goals.append(
                GoalItem(self.reminder_mgr._next_goal_id(), t, d, p_int, st)
            )
            self.reminder_mgr.save_goals()
            StorageManager.log_activity(f"Goals: Added goal '{t}'")
            self.show_view("reminders")

        ctk.CTkButton(goal_form, text="➕ Set Goal", command=add_goal, fg_color="#a855f7", hover_color="#9333ea").pack(fill="x", padx=10, pady=(0, 10))

        # Scrollable list of goals
        goal_scroll = ctk.CTkScrollableFrame(right_col, fg_color="transparent")
        goal_scroll.grid(row=2, column=0, sticky="nsew", padx=6, pady=(0, 10))

        if not self.reminder_mgr.goals:
            ctk.CTkLabel(goal_scroll, text="No goals set yet.", text_color="#94a3b8").pack(anchor="w", padx=10, pady=10)
        else:
            for g in self.reminder_mgr.goals:
                gf = ctk.CTkFrame(goal_scroll, corner_radius=8, fg_color="#1e293b")
                gf.pack(fill="x", padx=6, pady=6)

                header_box = ctk.CTkFrame(gf, fg_color="transparent")
                header_box.pack(fill="x", padx=10, pady=(8, 2))

                top_l = ctk.CTkLabel(header_box, text=f"{g.title} • {g.progress}% [{g.status}]\nTarget: {g.target_date}", font=ctk.CTkFont(size=11, weight="bold"), justify="left")
                top_l.pack(side="left")

                def bump_goal(goal=g):
                    goal.progress = min(100, goal.progress + 10)
                    if goal.progress == 100:
                        goal.status = "Completed"
                    self.reminder_mgr.save_goals()
                    self.show_view("reminders")

                def del_goal(gid=g.item_id):
                    self.reminder_mgr.goals = [x for x in self.reminder_mgr.goals if x.item_id != gid]
                    self.reminder_mgr.save_goals()
                    StorageManager.log_activity(f"Goals: Deleted ID {gid}")
                    self.show_view("reminders")

                ctk.CTkButton(header_box, text="🗑️", width=28, height=22, fg_color="#ef4444", hover_color="#dc2626", command=del_goal).pack(side="right", padx=2)
                ctk.CTkButton(header_box, text="+10%", width=46, height=22, fg_color="#10b981", hover_color="#059669", command=bump_goal).pack(side="right", padx=4)

                prog = ctk.CTkProgressBar(gf)
                prog.set(g.progress / 100.0)
                prog.pack(fill="x", padx=10, pady=(4, 8))

    # ══════════════════════ VIEW: SCHEDULE ══════════════════════
    def _render_schedule(self):
        container = ctk.CTkFrame(self.main_container, fg_color="transparent")
        container.grid(row=0, column=0, sticky="nsew")
        container.grid_rowconfigure(1, weight=1)
        container.grid_columnconfigure(0, weight=4)
        container.grid_columnconfigure(1, weight=6)

        ctk.CTkLabel(container, text="📅 Class Timetable & Routine", font=ctk.CTkFont(size=20, weight="bold")).grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 10))

        # Left Column: Add Class Form
        left_box = ctk.CTkFrame(container, corner_radius=12)
        left_box.grid(row=1, column=0, sticky="nsew", padx=(0, 10))

        ctk.CTkLabel(left_box, text="➕ Add Class Timetable Entry", font=ctk.CTkFont(size=14, weight="bold"), text_color="#38bdf8").pack(anchor="w", padx=16, pady=(14, 8))

        ctk.CTkLabel(left_box, text="Day of Week:").pack(anchor="w", padx=16)
        day_menu = ctk.CTkOptionMenu(left_box, values=ScheduleItem.DAYS)
        day_menu.set("Monday")
        day_menu.pack(fill="x", padx=16, pady=(0, 8))

        ctk.CTkLabel(left_box, text="Course / Subject:").pack(anchor="w", padx=16)
        subj_entry = ctk.CTkEntry(left_box, placeholder_text="e.g. CAP 460 - Python")
        subj_entry.pack(fill="x", padx=16, pady=(0, 8))

        ctk.CTkLabel(left_box, text="Start Time:").pack(anchor="w", padx=16)
        start_entry = ctk.CTkEntry(left_box, placeholder_text="e.g. 09:00 AM")
        start_entry.pack(fill="x", padx=16, pady=(0, 8))

        ctk.CTkLabel(left_box, text="End Time:").pack(anchor="w", padx=16)
        end_entry = ctk.CTkEntry(left_box, placeholder_text="e.g. 10:00 AM")
        end_entry.pack(fill="x", padx=16, pady=(0, 8))

        ctk.CTkLabel(left_box, text="Room / Venue:").pack(anchor="w", padx=16)
        room_entry = ctk.CTkEntry(left_box, placeholder_text="e.g. Block 34, Room 204")
        room_entry.pack(fill="x", padx=16, pady=(0, 8))

        ctk.CTkLabel(left_box, text="Instructor / Professor:").pack(anchor="w", padx=16)
        inst_entry = ctk.CTkEntry(left_box, placeholder_text="e.g. Mrs. Isha Bhatt")
        inst_entry.pack(fill="x", padx=16, pady=(0, 14))

        def save_class():
            s = subj_entry.get().strip()
            st = start_entry.get().strip()
            et = end_entry.get().strip()
            if not s or not st or not et:
                messagebox.showwarning("Incomplete", "Subject, Start Time, and End Time are required.")
                return
            new_item = ScheduleItem(
                item_id=self.schedule_mgr._next_id(),
                day=day_menu.get(),
                subject=s,
                start_time=st,
                end_time=et,
                room=room_entry.get().strip() or "TBD",
                instructor=inst_entry.get().strip() or "N/A",
            )
            self.schedule_mgr.items.append(new_item)
            self.schedule_mgr.save()
            StorageManager.log_activity(f"Schedule: Added class '{s}' on {day_menu.get()}")
            messagebox.showinfo("Saved", f"Class '{s}' scheduled on {day_menu.get()}!")
            self.show_view("schedule")

        ctk.CTkButton(left_box, text="💾 Save Class to Timetable", command=save_class, fg_color="#0284c7").pack(fill="x", padx=16, pady=(0, 16))

        # Right Column: View Timetable
        right_box = ctk.CTkScrollableFrame(container, corner_radius=12)
        right_box.grid(row=1, column=1, sticky="nsew", padx=(10, 0))

        ctk.CTkLabel(right_box, text="📋 Weekly Class Schedule", font=ctk.CTkFont(size=14, weight="bold"), text_color="#a855f7").pack(anchor="w", padx=10, pady=(10, 6))

        if not self.schedule_mgr.items:
            ctk.CTkLabel(right_box, text="No class timetable entries found. Add your first class on the left!", text_color="#94a3b8").pack(pady=20)
        else:
            day_order = {d: i for i, d in enumerate(ScheduleItem.DAYS)}
            sorted_classes = sorted(self.schedule_mgr.items, key=lambda x: (day_order.get(x.day, 99), x.start_time))
            for it in sorted_classes:
                card = ctk.CTkFrame(right_box, corner_radius=8, fg_color="#1e293b")
                card.pack(fill="x", padx=6, pady=4)

                top_bar = ctk.CTkFrame(card, fg_color="transparent")
                top_bar.pack(fill="x", padx=10, pady=(8, 2))

                ctk.CTkLabel(
                    top_bar,
                    text=f"📌 {it.day}: {it.subject} ({it.start_time} - {it.end_time})",
                    font=ctk.CTkFont(size=12, weight="bold"),
                    text_color="#38bdf8",
                ).pack(side="left")

                def del_class(cid=it.item_id):
                    self.schedule_mgr.items = [x for x in self.schedule_mgr.items if x.item_id != cid]
                    self.schedule_mgr.save()
                    StorageManager.log_activity(f"Schedule: Deleted class ID {cid}")
                    self.show_view("schedule")

                ctk.CTkButton(top_bar, text="🗑️", width=28, height=22, fg_color="#ef4444", hover_color="#dc2626", command=del_class).pack(side="right")

                ctk.CTkLabel(
                    card,
                    text=f"Venue: {it.room}  •  Faculty: {it.instructor}",
                    font=ctk.CTkFont(size=11),
                    text_color="#cbd5e1",
                ).pack(anchor="w", padx=10, pady=(0, 8))

    # ══════════════════════ VIEW: BUDGET (POCKET MONEY & TRANSACTIONS) ══════════════════════
    def _render_budget(self):
        container = ctk.CTkFrame(self.main_container, fg_color="transparent")
        container.grid(row=0, column=0, sticky="nsew")
        container.grid_rowconfigure(2, weight=1)
        container.grid_columnconfigure(0, weight=4)
        container.grid_columnconfigure(1, weight=5)

        # Header Title
        ctk.CTkLabel(
            container,
            text="💰 Pocket Budget & Financial Health",
            font=ctk.CTkFont(size=20, weight="bold"),
        ).grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 2))

        ctk.CTkLabel(
            container,
            text="Record pocket money, track daily campus expenses, and monitor net savings.",
            font=ctk.CTkFont(size=12),
            text_color="#94a3b8",
        ).grid(row=1, column=0, columnspan=2, sticky="w", pady=(0, 10))

        # Top 3 KPI Cards
        inc, exp, bal = self.budget_mgr.calculate_balance()
        kpi_frame = ctk.CTkFrame(container, corner_radius=12)
        kpi_frame.grid(row=2, column=0, columnspan=2, sticky="ew", pady=(0, 12))
        kpi_frame.grid_columnconfigure((0, 1, 2), weight=1)

        c1 = ctk.CTkFrame(kpi_frame, fg_color="transparent")
        c1.grid(row=0, column=0, padx=14, pady=10, sticky="w")
        ctk.CTkLabel(c1, text="TOTAL INCOME / POCKET MONEY", font=ctk.CTkFont(size=10, weight="bold"), text_color="#94a3b8").pack(anchor="w")
        ctk.CTkLabel(c1, text=f"₹{inc:,.2f}", font=ctk.CTkFont(size=20, weight="bold"), text_color="#38bdf8").pack(anchor="w")

        c2 = ctk.CTkFrame(kpi_frame, fg_color="transparent")
        c2.grid(row=0, column=1, padx=14, pady=10, sticky="w")
        ctk.CTkLabel(c2, text="TOTAL CAMPUS EXPENSES", font=ctk.CTkFont(size=10, weight="bold"), text_color="#94a3b8").pack(anchor="w")
        ctk.CTkLabel(c2, text=f"₹{exp:,.2f}", font=ctk.CTkFont(size=20, weight="bold"), text_color="#f87171").pack(anchor="w")

        c3 = ctk.CTkFrame(kpi_frame, fg_color="transparent")
        c3.grid(row=0, column=2, padx=14, pady=10, sticky="w")
        bal_status = "SURPLUS" if bal >= 0 else "DEFICIT"
        bal_color = "#4ade80" if bal >= 0 else "#f87171"
        ctk.CTkLabel(c3, text=f"NET BALANCE ({bal_status})", font=ctk.CTkFont(size=10, weight="bold"), text_color="#94a3b8").pack(anchor="w")
        ctk.CTkLabel(c3, text=f"₹{bal:,.2f}", font=ctk.CTkFont(size=20, weight="bold"), text_color=bal_color).pack(anchor="w")

        # Main 2-Column Split: Add Transaction Form (Left) & Transaction Ledger (Right)
        bottom_frame = ctk.CTkFrame(container, fg_color="transparent")
        bottom_frame.grid(row=3, column=0, columnspan=2, sticky="nsew")
        container.grid_rowconfigure(3, weight=1)
        bottom_frame.grid_rowconfigure(0, weight=1)
        bottom_frame.grid_columnconfigure(0, weight=4)
        bottom_frame.grid_columnconfigure(1, weight=5)

        # ── Left: Add Transaction Form ──
        form_box = ctk.CTkFrame(bottom_frame, corner_radius=12)
        form_box.grid(row=0, column=0, sticky="nsew", padx=(0, 10))

        ctk.CTkLabel(
            form_box,
            text="➕ Record Transaction / Pocket Money",
            font=ctk.CTkFont(size=14, weight="bold"),
            text_color="#38bdf8",
        ).pack(anchor="w", padx=16, pady=(14, 8))

        ctk.CTkLabel(form_box, text="Transaction Type:").pack(anchor="w", padx=16)
        type_seg = ctk.CTkSegmentedButton(form_box, values=["Expense", "Income"])
        type_seg.set("Expense")
        type_seg.pack(fill="x", padx=16, pady=(0, 10))

        ctk.CTkLabel(form_box, text="Category / Source:").pack(anchor="w", padx=16)
        expense_cats = TransactionItem.CATEGORIES
        income_cats = ["Pocket Money / Allowance", "Salary / Freelance", "Gift / Festival", "Cashback / Refund", "Scholarship", "Others"]

        cat_combo = ctk.CTkComboBox(form_box, values=expense_cats)
        cat_combo.set("Food")
        cat_combo.pack(fill="x", padx=16, pady=(0, 10))

        def on_type_change(val):
            if val == "Income":
                cat_combo.configure(values=income_cats)
                cat_combo.set("Pocket Money / Allowance")
            else:
                cat_combo.configure(values=expense_cats)
                cat_combo.set("Food")

        type_seg.configure(command=on_type_change)

        ctk.CTkLabel(form_box, text="Amount (₹):").pack(anchor="w", padx=16)
        amt_entry = ctk.CTkEntry(form_box, placeholder_text="e.g. 250 or 5000")
        amt_entry.pack(fill="x", padx=16, pady=(0, 10))

        ctk.CTkLabel(form_box, text="Date (YYYY-MM-DD):").pack(anchor="w", padx=16)
        t_date_entry = ctk.CTkEntry(form_box, placeholder_text="YYYY-MM-DD")
        t_date_entry.insert(0, str(date.today()))
        t_date_entry.pack(fill="x", padx=16, pady=(0, 10))

        ctk.CTkLabel(form_box, text="Note / Description:").pack(anchor="w", padx=16)
        note_entry = ctk.CTkEntry(form_box, placeholder_text="e.g. Campus cafeteria lunch / Monthly allowance")
        note_entry.pack(fill="x", padx=16, pady=(0, 14))

        def save_transaction():
            t_type = type_seg.get()
            cat = cat_combo.get().strip() or ("Food" if t_type == "Expense" else "Allowance")
            amt_str = amt_entry.get().strip()
            t_date = t_date_entry.get().strip() or str(date.today())
            note = note_entry.get().strip()

            try:
                amt = float(amt_str)
                if amt <= 0:
                    raise ValueError
            except ValueError:
                messagebox.showerror("Invalid Amount", "Please enter a valid positive numeric amount (e.g. 150).")
                return

            new_txn = TransactionItem(
                item_id=self.budget_mgr._next_id(),
                t_type=t_type,
                category=cat,
                amount=amt,
                date=t_date,
                note=note,
            )
            self.budget_mgr.transactions.append(new_txn)
            self.budget_mgr.save()
            StorageManager.log_activity(f"Budget: Recorded {t_type} ₹{amt:.2f} under '{cat}'")
            messagebox.showinfo("Recorded", f"Successfully recorded {t_type} of ₹{amt:,.2f}!")
            self.show_view("budget")

        ctk.CTkButton(form_box, text="💾 Save Transaction", command=save_transaction, fg_color="#10b981", hover_color="#059669").pack(fill="x", padx=16, pady=(0, 8))

        def export_csv_action():
            self.budget_mgr.export_csv_report()
            csv_path = os.path.join(REPORTS_DIR, "expenses_report.csv")
            messagebox.showinfo("Exported", f"Successfully exported financial report to:\n\n{csv_path}")

        ctk.CTkButton(form_box, text="📥 Export CSV Ledger Report", command=export_csv_action, fg_color="#0284c7").pack(fill="x", padx=16, pady=(0, 16))

        # ── Right: Transaction History ──
        history_box = ctk.CTkScrollableFrame(bottom_frame, corner_radius=12)
        history_box.grid(row=0, column=1, sticky="nsew", padx=(10, 0))

        ctk.CTkLabel(
            history_box,
            text="📜 Transaction Ledger History",
            font=ctk.CTkFont(size=14, weight="bold"),
            text_color="#f59e0b",
        ).pack(anchor="w", padx=10, pady=(10, 6))

        if not self.budget_mgr.transactions:
            ctk.CTkLabel(history_box, text="No transactions logged yet. Add your income or expense on the left!", text_color="#94a3b8").pack(pady=20)
        else:
            for t in sorted(self.budget_mgr.transactions, key=lambda x: x.date, reverse=True):
                rf = ctk.CTkFrame(history_box, corner_radius=8, fg_color="#1e293b")
                rf.pack(fill="x", padx=6, pady=4)

                is_inc = t.t_type.lower() == "income"
                sign = "+" if is_inc else "-"
                amt_color = "#4ade80" if is_inc else "#f87171"
                type_badge = "[INCOME]" if is_inc else "[EXPENSE]"

                left_info = ctk.CTkFrame(rf, fg_color="transparent")
                left_info.pack(side="left", padx=10, pady=8)

                ctk.CTkLabel(
                    left_info,
                    text=f"{type_badge} {t.category}  •  {t.date}",
                    font=ctk.CTkFont(size=12, weight="bold"),
                    text_color=amt_color,
                    anchor="w",
                ).pack(anchor="w")

                if t.note:
                    ctk.CTkLabel(
                        left_info,
                        text=f"Note: {t.note}",
                        font=ctk.CTkFont(size=11),
                        text_color="#cbd5e1",
                        anchor="w",
                    ).pack(anchor="w")

                right_controls = ctk.CTkFrame(rf, fg_color="transparent")
                right_controls.pack(side="right", padx=10, pady=8)

                ctk.CTkLabel(
                    right_controls,
                    text=f"{sign}₹{t.amount:,.2f}",
                    font=ctk.CTkFont(size=13, weight="bold"),
                    text_color=amt_color,
                ).pack(side="left", padx=(0, 10))

                def del_txn(tid=t.item_id):
                    self.budget_mgr.transactions = [x for x in self.budget_mgr.transactions if x.item_id != tid]
                    self.budget_mgr.save()
                    StorageManager.log_activity(f"Budget: Deleted transaction ID {tid}")
                    self.show_view("budget")

                ctk.CTkButton(
                    right_controls,
                    text="🗑️",
                    width=28,
                    height=24,
                    fg_color="#ef4444",
                    hover_color="#dc2626",
                    command=del_txn,
                ).pack(side="right")

    # ══════════════════════ VIEW: DATA VAULT & BACKUPS ══════════════════════
    def _render_vault(self):
        container = ctk.CTkFrame(self.main_container, fg_color="transparent")
        container.grid(row=0, column=0, sticky="nsew")
        container.grid_rowconfigure(1, weight=1)
        container.grid_columnconfigure(0, weight=1)
        container.grid_columnconfigure(1, weight=1)

        ctk.CTkLabel(container, text="📂 Data Vault, Backups & Audit Logs", font=ctk.CTkFont(size=20, weight="bold")).grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 14))

        # Left Column: Backup & Restore
        left_box = ctk.CTkFrame(container, corner_radius=12)
        left_box.grid(row=1, column=0, sticky="nsew", padx=(0, 10))

        ctk.CTkLabel(left_box, text="💾 Binary Snapshot Archive (.bak)", font=ctk.CTkFont(size=14, weight="bold"), text_color="#38bdf8").pack(anchor="w", padx=16, pady=(14, 6))

        ctk.CTkLabel(
            left_box,
            text="Create an encrypted binary snapshot of your diary,\nnotes, timetable, budget, and task list.",
            font=ctk.CTkFont(size=11),
            text_color="#94a3b8",
            justify="left",
        ).pack(anchor="w", padx=16, pady=(0, 12))

        def create_backup_action():
            path = StorageManager.create_binary_backup()
            fname = os.path.basename(path)
            messagebox.showinfo("Backup Created", f"Successfully created binary backup:\n\n{fname}\n\nStored in backups/ folder.")
            self.show_view("vault")

        ctk.CTkButton(left_box, text="📦 Pack Binary Backup Now", command=create_backup_action, fg_color="#0284c7").pack(fill="x", padx=16, pady=(0, 20))

        # Restore section
        ctk.CTkLabel(left_box, text="🔄 Restore from Existing Backup", font=ctk.CTkFont(size=14, weight="bold"), text_color="#f59e0b").pack(anchor="w", padx=16, pady=(0, 6))

        baks = StorageManager.list_backups()
        if not baks:
            ctk.CTkLabel(left_box, text="No .bak files found in backups/ directory.", text_color="#94a3b8").pack(anchor="w", padx=16, pady=(0, 14))
        else:
            bak_menu = ctk.CTkOptionMenu(left_box, values=baks)
            bak_menu.set(baks[0])
            bak_menu.pack(fill="x", padx=16, pady=(0, 10))

            def restore_action():
                selected_bak = bak_menu.get()
                if not selected_bak:
                    return
                confirm = messagebox.askyesno("Confirm Restore", f"Are you sure you want to restore from:\n{selected_bak}?\n\nCurrent unsaved data will be replaced.")
                if confirm:
                    full_p = os.path.join(BACKUP_DIR, selected_bak)
                    StorageManager.restore_binary_backup(full_p)
                    self.reload_all_managers()
                    messagebox.showinfo("Restored", "All data successfully restored from backup snapshot!")
                    self.show_view("dashboard")

            ctk.CTkButton(left_box, text="🔄 Restore Selected Backup", command=restore_action, fg_color="#ef4444", hover_color="#dc2626").pack(fill="x", padx=16, pady=(0, 16))

        # Right Column: Audit Logs
        right_box = ctk.CTkFrame(container, corner_radius=12)
        right_box.grid(row=1, column=1, sticky="nsew", padx=(10, 0))

        ctk.CTkLabel(right_box, text="📜 Real-Time Audit Log History", font=ctk.CTkFont(size=14, weight="bold"), text_color="#a855f7").pack(anchor="w", padx=16, pady=(14, 6))

        logs_txt = ctk.CTkTextbox(right_box)
        logs_txt.pack(fill="both", expand=True, padx=16, pady=(0, 16))

        log_lines = StorageManager.read_activity_log(max_lines=60)
        if log_lines:
            logs_txt.insert("0.0", "".join(reversed(log_lines)))
        else:
            logs_txt.insert("0.0", "No system activity logged yet.")


def main():
    app = LifeSyncDesktopApp()
    app.mainloop()


if __name__ == "__main__":
    main()
