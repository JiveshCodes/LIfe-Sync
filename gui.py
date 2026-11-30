"""
LifeSync – Modern Desktop GUI Edition built with CustomTkinter
Personal Life Management System & Digital Journal

Course: CAP 460 - Basics of Python
Author: Jivesh Gupta (Reg. No: 12410255)
Supervisor: Mrs. Isha Bhatt, Lovely Professional University
"""

import sys
import os
from datetime import datetime, date
import tkinter as tk
from tkinter import messagebox, ttk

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
        self.geometry("1100x720")
        self.minsize(980, 640)

        # Initialize Data Managers
        self.schedule_mgr = ScheduleManager()
        self.study_mgr = StudyPlanner()
        self.budget_mgr = BudgetManager()
        self.task_mgr = TaskManager()
        self.reminder_mgr = ReminderGoalManager()
        self.diary_mgr = DiaryManager()
        self.notes_mgr = NotesManager()

        # Build Main Layout (Sidebar + Content Frame)
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)

        self._build_sidebar()
        self._build_content_area()

        # Show default view: Dashboard
        self.show_view("dashboard")

    # ──────────────────────── SIDEBAR ────────────────────────
    def _build_sidebar(self):
        self.sidebar_frame = ctk.CTkFrame(self, width=220, corner_radius=0)
        self.sidebar_frame.grid(row=0, column=0, sticky="nsew")
        self.sidebar_frame.grid_rowconfigure(9, weight=1)

        # Brand Header
        self.logo_label = ctk.CTkLabel(
            self.sidebar_frame,
            text="⚡ LifeSync",
            font=ctk.CTkFont(size=20, weight="bold"),
            text_color="#38bdf8",
        )
        self.logo_label.grid(row=0, column=0, padx=20, pady=(20, 4), sticky="w")

        self.sub_label = ctk.CTkLabel(
            self.sidebar_frame,
            text="Personal Life OS • Desktop",
            font=ctk.CTkFont(size=11),
            text_color="#94a3b8",
        )
        self.sub_label.grid(row=1, column=0, padx=20, pady=(0, 20), sticky="w")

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
            btn.grid(row=idx, column=0, padx=12, pady=3, sticky="ew")
            self.nav_buttons[view_id] = btn

        # Bottom Profile & Theme toggle
        self.theme_label = ctk.CTkLabel(self.sidebar_frame, text="Appearance Theme:", font=ctk.CTkFont(size=11))
        self.theme_label.grid(row=10, column=0, padx=20, pady=(10, 0), sticky="w")

        self.theme_menu = ctk.CTkOptionMenu(
            self.sidebar_frame,
            values=["Dark", "Light", "System"],
            command=self.change_theme,
            height=28,
        )
        self.theme_menu.grid(row=11, column=0, padx=20, pady=(4, 20), sticky="ew")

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
        sub.grid(row=1, column=0, columnspan=4, sticky="w", pady=(0, 20))

        # 4 KPI Summary Cards
        open_tasks = sum(1 for t in self.task_mgr.tasks if not t.completed)
        inc, exp, bal = self.budget_mgr.calculate_balance()
        pinned_n = sum(1 for n in self.notes_mgr.notes if n.is_pinned)

        cards = [
            ("OPEN TASKS", str(open_tasks), f"{len(self.task_mgr.tasks)} total items", "#38bdf8"),
            ("DIARY ENTRIES", str(len(self.diary_mgr.entries)), "Logged reflections", "#a855f7"),
            ("PINNED NOTES", str(pinned_n), f"{len(self.notes_mgr.notes)} quick ideas", "#f59e0b"),
            ("POCKET BALANCE", f"₹{bal:,.0f}", f"+₹{inc:.0f} | -₹{exp:.0f}", "#4ade80" if bal >= 0 else "#f87171"),
        ]

        for col, (label, val, foot, color) in enumerate(cards):
            card = ctk.CTkFrame(scroll, corner_radius=12)
            card.grid(row=2, column=col, padx=6, pady=6, sticky="ew")

            ctk.CTkLabel(card, text=label, font=ctk.CTkFont(size=11, weight="bold"), text_color="#94a3b8").pack(anchor="w", padx=14, pady=(12, 0))
            ctk.CTkLabel(card, text=val, font=ctk.CTkFont(size=24, weight="bold"), text_color=color).pack(anchor="w", padx=14, pady=2)
            ctk.CTkLabel(card, text=foot, font=ctk.CTkFont(size=10), text_color="#64748b").pack(anchor="w", padx=14, pady=(0, 12))

        # Quick Add Row
        quick_frame = ctk.CTkFrame(scroll, corner_radius=12)
        quick_frame.grid(row=3, column=0, columnspan=4, padx=6, pady=16, sticky="ew")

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

        # 2 Column Split: Focus Tasks & Pinned Notes
        left_frame = ctk.CTkFrame(scroll, corner_radius=12)
        left_frame.grid(row=4, column=0, columnspan=2, padx=6, pady=8, sticky="nsew")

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
        right_frame.grid(row=4, column=2, columnspan=2, padx=6, pady=8, sticky="nsew")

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
        container.grid_columnconfigure(0, weight=1)
        container.grid_columnconfigure(1, weight=1)

        ctk.CTkLabel(container, text="📖 Personal Diary & Mood Log", font=ctk.CTkFont(size=20, weight="bold")).grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 14))

        # Left Column: Compose
        compose_box = ctk.CTkFrame(container, corner_radius=12)
        compose_box.grid(row=1, column=0, sticky="nsew", padx=(0, 10))

        ctk.CTkLabel(compose_box, text="✍️ Write Today's Reflection", font=ctk.CTkFont(size=14, weight="bold"), text_color="#38bdf8").pack(anchor="w", padx=16, pady=(14, 8))

        ctk.CTkLabel(compose_box, text="Entry Title:").pack(anchor="w", padx=16)
        title_entry = ctk.CTkEntry(compose_box, placeholder_text="e.g. Completed Python desktop GUI")
        title_entry.pack(fill="x", padx=16, pady=(0, 10))

        ctk.CTkLabel(compose_box, text="How was your mood today?").pack(anchor="w", padx=16)
        mood_opts = list(DiaryEntry.MOODS.keys())
        mood_select = ctk.CTkOptionMenu(compose_box, values=mood_opts)
        mood_select.set("Productive")
        mood_select.pack(fill="x", padx=16, pady=(0, 10))

        ctk.CTkLabel(compose_box, text="Journal Story & Thoughts:").pack(anchor="w", padx=16)
        content_txt = ctk.CTkTextbox(compose_box, height=160)
        content_txt.pack(fill="both", expand=True, padx=16, pady=(0, 10))

        ctk.CTkLabel(compose_box, text="✨ What are you grateful for today? (Optional):").pack(anchor="w", padx=16)
        grat_entry = ctk.CTkEntry(compose_box, placeholder_text="e.g. Good family, productive learning")
        grat_entry.pack(fill="x", padx=16, pady=(0, 14))

        def save_diary():
            t = title_entry.get().strip()
            c = content_txt.get("0.0", "end").strip()
            if not t or not c:
                messagebox.showwarning("Incomplete", "Please enter both Title and Content.")
                return
            new_e = DiaryEntry(
                item_id=self.diary_mgr._next_id(),
                entry_date=str(date.today()),
                title=t,
                content=c,
                mood=mood_select.get(),
                gratitude=grat_entry.get().strip(),
            )
            self.diary_mgr.entries.append(new_e)
            self.diary_mgr.save()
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

                header = ctk.CTkLabel(card, text=f"📅 {e.entry_date} • {e.mood} {e.mood_emoji}\n{e.title}", font=ctk.CTkFont(size=12, weight="bold"), anchor="w", justify="left")
                header.pack(anchor="w", padx=10, pady=(8, 4))

                body = ctk.CTkLabel(card, text=e.content, font=ctk.CTkFont(size=11), text_color="#cbd5e1", wraplength=340, justify="left")
                body.pack(anchor="w", padx=10, pady=(0, 6))

                if e.gratitude:
                    ctk.CTkLabel(card, text=f"✨ Grateful: {e.gratitude}", font=ctk.CTkFont(size=10), text_color="#38bdf8", justify="left").pack(anchor="w", padx=10, pady=(0, 6))

                def del_e(eid=e.item_id):
                    self.diary_mgr.entries = [x for x in self.diary_mgr.entries if x.item_id != eid]
                    self.diary_mgr.save()
                    self.show_view("diary")

                ctk.CTkButton(card, text="Delete Entry", width=90, height=22, fg_color="#ef4444", hover_color="#dc2626", command=del_e).pack(anchor="e", padx=10, pady=(0, 8))

    # ══════════════════════ VIEW: QUICK NOTES ══════════════════════
    def _render_notes(self):
        container = ctk.CTkFrame(self.main_container, fg_color="transparent")
        container.grid(row=0, column=0, sticky="nsew")
        container.grid_rowconfigure(1, weight=1)
        container.grid_columnconfigure(0, weight=1)
        container.grid_columnconfigure(1, weight=1)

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
            self.show_view("notes")

        ctk.CTkButton(left_add, text="💾 Save Note", command=save_note, fg_color="#f59e0b", hover_color="#d97706").pack(fill="x", padx=16, pady=(0, 16))

        # View Notes List
        right_list = ctk.CTkScrollableFrame(container, corner_radius=12)
        right_list.grid(row=1, column=1, sticky="nsew", padx=(10, 0))

        ctk.CTkLabel(right_list, text="📋 Saved Notes", font=ctk.CTkFont(size=14, weight="bold"), text_color="#38bdf8").pack(anchor="w", padx=10, pady=(10, 6))

        if not self.notes_mgr.notes:
            ctk.CTkLabel(right_list, text="No notes saved yet.", text_color="#94a3b8").pack(padx=10, pady=20)
        else:
            sorted_notes = sorted(self.notes_mgr.notes, key=lambda x: (not x.is_pinned, x.updated_at))
            for note in sorted_notes:
                card = ctk.CTkFrame(right_list, corner_radius=8, fg_color="#1c2638" if note.is_pinned else "#1e293b")
                card.pack(fill="x", padx=6, pady=6)

                pin_str = "📌 PINNED • " if note.is_pinned else ""
                ctk.CTkLabel(card, text=f"{pin_str}{note.title} ({note.category})", font=ctk.CTkFont(size=12, weight="bold"), text_color="#f59e0b" if note.is_pinned else "#f8fafc", anchor="w").pack(anchor="w", padx=10, pady=(8, 2))
                ctk.CTkLabel(card, text=note.content, font=ctk.CTkFont(size=11), text_color="#cbd5e1", wraplength=340, justify="left").pack(anchor="w", padx=10, pady=(0, 6))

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

        # Add task bar
        add_bar = ctk.CTkFrame(scroll, corner_radius=8)
        add_bar.pack(fill="x", padx=10, pady=(6, 14))

        task_inp = ctk.CTkEntry(add_bar, placeholder_text="Enter new task...", width=400)
        task_inp.pack(side="left", padx=10, pady=8, fill="x", expand=True)

        prio_dd = ctk.CTkOptionMenu(add_bar, values=["High", "Medium", "Low"], width=90)
        prio_dd.set("Medium")
        prio_dd.pack(side="left", padx=6, pady=8)

        def add_task_btn():
            v = task_inp.get().strip()
            if v:
                self.task_mgr.tasks.append(
                    TaskItem(self.task_mgr._next_id(), v, prio_dd.get(), False, str(date.today()))
                )
                self.task_mgr.save()
                self.show_view("tasks")

        ctk.CTkButton(add_bar, text="Add Task", command=add_task_btn, fg_color="#10b981", hover_color="#059669", width=90).pack(side="left", padx=10, pady=8)

        if not self.task_mgr.tasks:
            ctk.CTkLabel(scroll, text="No tasks on your board.", text_color="#94a3b8").pack(pady=20)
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
                title_lbl = ctk.CTkLabel(
                    row,
                    text=f"{striked} [{t.priority}]",
                    font=ctk.CTkFont(size=13, weight="bold" if not t.completed else "normal"),
                    text_color="#64748b" if t.completed else "#f8fafc",
                )
                title_lbl.pack(side="left", padx=6, pady=8)

                def del_t(tid=t.item_id):
                    self.task_mgr.tasks = [x for x in self.task_mgr.tasks if x.item_id != tid]
                    self.task_mgr.save()
                    self.show_view("tasks")

                ctk.CTkButton(row, text="🗑️", width=30, height=24, fg_color="#ef4444", hover_color="#dc2626", command=del_t).pack(side="right", padx=10, pady=8)

    # ══════════════════════ VIEW: REMINDERS & GOALS ══════════════════════
    def _render_reminders(self):
        container = ctk.CTkFrame(self.main_container, fg_color="transparent")
        container.grid(row=0, column=0, sticky="nsew")
        container.grid_rowconfigure(1, weight=1)
        container.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(container, text="🔔 Reminders & Personal Goals", font=ctk.CTkFont(size=20, weight="bold")).grid(row=0, column=0, sticky="w", pady=(0, 10))

        scroll = ctk.CTkScrollableFrame(container, corner_radius=12)
        scroll.grid(row=1, column=0, sticky="nsew")

        # Reminders section
        ctk.CTkLabel(scroll, text="📌 Active Date Reminders", font=ctk.CTkFont(size=14, weight="bold"), text_color="#38bdf8").pack(anchor="w", padx=10, pady=(6, 4))

        if not self.reminder_mgr.reminders:
            ctk.CTkLabel(scroll, text="No reminders configured.", text_color="#94a3b8").pack(anchor="w", padx=10, pady=4)
        else:
            today = date.today()
            for r in sorted(self.reminder_mgr.reminders, key=lambda x: x.event_date):
                rf = ctk.CTkFrame(scroll, corner_radius=8, fg_color="#1e293b")
                rf.pack(fill="x", padx=10, pady=4)

                try:
                    delta = (datetime.strptime(r.event_date, "%Y-%m-%d").date() - today).days
                    d_txt = "🚨 TODAY!" if delta == 0 else (f"in {delta}d" if delta > 0 else f"{abs(delta)}d ago")
                except Exception:
                    d_txt = "—"

                ctk.CTkLabel(rf, text=f"{r.title} ({r.event_date} • {d_txt})", font=ctk.CTkFont(size=12, weight="bold")).pack(side="left", padx=10, pady=8)

                def del_rem(rid=r.item_id):
                    self.reminder_mgr.reminders = [x for x in self.reminder_mgr.reminders if x.item_id != rid]
                    self.reminder_mgr.save_reminders()
                    self.show_view("reminders")

                ctk.CTkButton(rf, text="Delete", width=60, height=22, fg_color="#ef4444", hover_color="#dc2626", command=del_rem).pack(side="right", padx=10, pady=8)

        # Personal Goals section
        ctk.CTkLabel(scroll, text="🎯 Ambitions & Habit Progress", font=ctk.CTkFont(size=14, weight="bold"), text_color="#a855f7").pack(anchor="w", padx=10, pady=(16, 4))

        if not self.reminder_mgr.goals:
            ctk.CTkLabel(scroll, text="No goals set yet.", text_color="#94a3b8").pack(anchor="w", padx=10, pady=4)
        else:
            for g in self.reminder_mgr.goals:
                gf = ctk.CTkFrame(scroll, corner_radius=8, fg_color="#1e293b")
                gf.pack(fill="x", padx=10, pady=6)

                top_l = ctk.CTkLabel(gf, text=f"{g.title} • {g.progress}% [{g.status}]", font=ctk.CTkFont(size=12, weight="bold"))
                top_l.pack(anchor="w", padx=10, pady=(6, 2))

                prog = ctk.CTkProgressBar(gf)
                prog.set(g.progress / 100.0)
                prog.pack(fill="x", padx=10, pady=(2, 6))

    # ══════════════════════ VIEW: SCHEDULE ══════════════════════
    def _render_schedule(self):
        container = ctk.CTkFrame(self.main_container, fg_color="transparent")
        container.grid(row=0, column=0, sticky="nsew")
        container.grid_rowconfigure(1, weight=1)
        container.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(container, text="📅 Class Timetable & Schedule", font=ctk.CTkFont(size=20, weight="bold")).grid(row=0, column=0, sticky="w", pady=(0, 10))

        scroll = ctk.CTkScrollableFrame(container, corner_radius=12)
        scroll.grid(row=1, column=0, sticky="nsew")

        if not self.schedule_mgr.items:
            ctk.CTkLabel(scroll, text="No class timetable entries found.", text_color="#94a3b8").pack(pady=20)
        else:
            day_order = {d: i for i, d in enumerate(ScheduleItem.DAYS)}
            sorted_classes = sorted(self.schedule_mgr.items, key=lambda x: (day_order.get(x.day, 99), x.start_time))
            for it in sorted_classes:
                card = ctk.CTkFrame(scroll, corner_radius=8, fg_color="#1e293b")
                card.pack(fill="x", padx=10, pady=4)

                ctk.CTkLabel(card, text=f"📌 {it.day}: {it.subject} ({it.start_time} - {it.end_time})", font=ctk.CTkFont(size=13, weight="bold"), text_color="#38bdf8").pack(anchor="w", padx=10, pady=(8, 2))
                ctk.CTkLabel(card, text=f"Venue: {it.room} • Faculty: {it.instructor}", font=ctk.CTkFont(size=11), text_color="#cbd5e1").pack(anchor="w", padx=10, pady=(0, 8))

    # ══════════════════════ VIEW: BUDGET ══════════════════════
    def _render_budget(self):
        container = ctk.CTkFrame(self.main_container, fg_color="transparent")
        container.grid(row=0, column=0, sticky="nsew")
        container.grid_rowconfigure(1, weight=1)
        container.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(container, text="💰 Pocket Budget & Expense Ledger", font=ctk.CTkFont(size=20, weight="bold")).grid(row=0, column=0, sticky="w", pady=(0, 10))

        scroll = ctk.CTkScrollableFrame(container, corner_radius=12)
        scroll.grid(row=1, column=0, sticky="nsew")

        inc, exp, bal = self.budget_mgr.calculate_balance()
        kpi_row = ctk.CTkFrame(scroll, corner_radius=10)
        kpi_row.pack(fill="x", padx=10, pady=6)

        ctk.CTkLabel(kpi_row, text=f"Total Income: ₹{inc:,.2f}", font=ctk.CTkFont(size=13, weight="bold"), text_color="#38bdf8").pack(side="left", padx=20, pady=12)
        ctk.CTkLabel(kpi_row, text=f"Total Expenses: ₹{exp:,.2f}", font=ctk.CTkFont(size=13, weight="bold"), text_color="#f87171").pack(side="left", padx=20, pady=12)
        ctk.CTkLabel(kpi_row, text=f"Net Balance: ₹{bal:,.2f}", font=ctk.CTkFont(size=13, weight="bold"), text_color="#4ade80" if bal >= 0 else "#f87171").pack(side="left", padx=20, pady=12)

        ctk.CTkLabel(scroll, text="Transaction History:", font=ctk.CTkFont(size=14, weight="bold")).pack(anchor="w", padx=10, pady=(12, 6))

        if not self.budget_mgr.transactions:
            ctk.CTkLabel(scroll, text="No transactions logged.", text_color="#94a3b8").pack(padx=10, pady=10)
        else:
            for t in sorted(self.budget_mgr.transactions, key=lambda x: x.date, reverse=True):
                rf = ctk.CTkFrame(scroll, corner_radius=8, fg_color="#1e293b")
                rf.pack(fill="x", padx=10, pady=3)

                sign = "+" if t.t_type.lower() == "income" else "-"
                color = "#4ade80" if t.t_type.lower() == "income" else "#f87171"
                ctk.CTkLabel(rf, text=f"{t.date} • {t.category}: {t.note or 'N/A'}", font=ctk.CTkFont(size=12)).pack(side="left", padx=10, pady=6)
                ctk.CTkLabel(rf, text=f"{sign}₹{t.amount:.2f}", font=ctk.CTkFont(size=12, weight="bold"), text_color=color).pack(side="right", padx=10, pady=6)


def main():
    app = LifeSyncDesktopApp()
    app.mainloop()


if __name__ == "__main__":
    main()
