"""
LifeSync – Modern Personal Life Operating System & Digital Journal
Engineered with premium UI/UX, interactive cards, micro-interactions, and visual hierarchy.

Course: CAP 460 - Basics of Python
Author: Jivesh Gupta (Reg. No: 12410255)
Supervisor: Mrs. Isha Bhatt, Lovely Professional University
"""

import sys
import os
from datetime import datetime, date, timedelta
import pandas as pd
import streamlit as st

# Ensure project root is in path
ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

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

# ─────────────────────────── PAGE CONFIG ───────────────────────────
st.set_page_config(
    page_title="LifeSync | Personal Life OS",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────── DESIGN SYSTEM (CSS) ───────────────────
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
    }

    /* ---- Color Tokens ---- */
    :root {
        --primary: #38bdf8;
        --primary-glow: rgba(56, 189, 248, 0.25);
        --bg-card: rgba(30, 41, 59, 0.7);
        --border-card: rgba(148, 163, 184, 0.12);
        --text-muted: #94a3b8;
    }

    /* ---- Top Greeting Header ---- */
    .hero-container {
        background: linear-gradient(135deg, rgba(14, 165, 233, 0.12) 0%, rgba(99, 102, 241, 0.08) 50%, rgba(15, 23, 42, 0.5) 100%);
        border: 1px solid rgba(56, 189, 248, 0.2);
        border-radius: 18px;
        padding: 24px 28px;
        margin-bottom: 24px;
        backdrop-filter: blur(10px);
        position: relative;
    }
    .hero-title {
        font-size: 1.85rem;
        font-weight: 800;
        background: linear-gradient(90deg, #f8fafc 0%, #38bdf8 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 4px;
        letter-spacing: -0.02em;
    }
    .hero-subtitle {
        color: #94a3b8;
        font-size: 0.95rem;
        font-weight: 500;
    }

    /* ---- Modern Metric Cards with Hover lift ---- */
    .kpi-card {
        background: linear-gradient(180deg, rgba(30, 41, 59, 0.85) 0%, rgba(15, 23, 42, 0.9) 100%);
        border: 1px solid rgba(148, 163, 184, 0.15);
        border-radius: 16px;
        padding: 20px 22px;
        box-shadow: 0 10px 25px -5px rgba(0, 0, 0, 0.25);
        transition: transform 0.2s ease, border-color 0.2s ease, box-shadow 0.2s ease;
        height: 125px;
        display: flex;
        flex-direction: column;
        justify-content: space-between;
    }
    .kpi-card:hover {
        transform: translateY(-3px);
        border-color: rgba(56, 189, 248, 0.4);
        box-shadow: 0 16px 30px -10px rgba(56, 189, 248, 0.2);
    }
    .kpi-label {
        font-size: 0.76rem;
        text-transform: uppercase;
        font-weight: 700;
        letter-spacing: 0.08em;
        color: #94a3b8;
    }
    .kpi-val {
        font-size: 2.1rem;
        font-weight: 800;
        color: #f8fafc;
        letter-spacing: -0.02em;
        line-height: 1;
    }
    .kpi-foot {
        font-size: 0.78rem;
        color: #64748b;
        font-weight: 500;
    }
    .kpi-foot span {
        font-weight: 600;
    }

    /* ---- Interactive Surface Cards ---- */
    .surface-card {
        background: rgba(30, 41, 59, 0.65);
        border: 1px solid rgba(148, 163, 184, 0.14);
        border-radius: 14px;
        padding: 18px 20px;
        margin-bottom: 14px;
        backdrop-filter: blur(8px);
        transition: border-color 0.18s ease;
    }
    .surface-card:hover {
        border-color: rgba(56, 189, 248, 0.35);
    }

    /* ---- Task Interactive Row ---- */
    .task-row {
        background: rgba(15, 23, 42, 0.6);
        border: 1px solid rgba(148, 163, 184, 0.1);
        border-radius: 10px;
        padding: 10px 14px;
        margin-bottom: 8px;
        display: flex;
        align-items: center;
        justify-content: space-between;
    }
    .task-title-open {
        color: #f1f5f9;
        font-weight: 600;
        font-size: 0.94rem;
    }
    .task-title-done {
        color: #64748b;
        text-decoration: line-through;
        font-size: 0.94rem;
    }

    /* ---- Badges & Pills ---- */
    .pill {
        display: inline-block;
        padding: 2px 10px;
        border-radius: 20px;
        font-size: 0.72rem;
        font-weight: 700;
        letter-spacing: 0.03em;
    }
    .pill-high    { background: rgba(239, 68, 68, 0.18); color: #f87171; border: 1px solid rgba(239, 68, 68, 0.35); }
    .pill-medium  { background: rgba(245, 158, 11, 0.18); color: #fbbf24; border: 1px solid rgba(245, 158, 11, 0.35); }
    .pill-low     { background: rgba(16, 185, 129, 0.18); color: #34d399; border: 1px solid rgba(16, 185, 129, 0.35); }
    .pill-mood    { background: rgba(56, 189, 248, 0.15); color: #38bdf8; border: 1px solid rgba(56, 189, 248, 0.3); }
    .pill-due     { background: rgba(148, 163, 184, 0.15); color: #cbd5e1; border: 1px solid rgba(148, 163, 184, 0.25); }

    /* ---- Alert Banners ---- */
    .urgent-box {
        background: linear-gradient(90deg, rgba(220, 38, 38, 0.2) 0%, rgba(30, 41, 59, 0.6) 100%);
        border: 1px solid rgba(239, 68, 68, 0.45);
        border-left: 5px solid #ef4444;
        border-radius: 12px;
        padding: 14px 18px;
        margin-bottom: 16px;
        color: #fecaca;
    }
    .flashback-box {
        background: linear-gradient(90deg, rgba(37, 99, 235, 0.2) 0%, rgba(30, 41, 59, 0.6) 100%);
        border: 1px solid rgba(59, 130, 246, 0.4);
        border-left: 5px solid #3b82f6;
        border-radius: 12px;
        padding: 14px 18px;
        margin-bottom: 16px;
        color: #dbeafe;
    }

    /* ---- Note Sticky Cards ---- */
    .note-card {
        background: linear-gradient(145deg, #1e293b 0%, #0f172a 100%);
        border: 1px solid rgba(148, 163, 184, 0.14);
        border-radius: 12px;
        padding: 16px 18px;
        margin-bottom: 14px;
        box-shadow: 0 4px 12px rgba(0,0,0,0.2);
    }
    .note-card-pinned {
        background: linear-gradient(145deg, rgba(30, 41, 59, 0.9) 0%, rgba(20, 29, 47, 0.95) 100%);
        border: 1px solid rgba(245, 158, 11, 0.4);
        border-top: 3px solid #f59e0b;
        border-radius: 12px;
        padding: 16px 18px;
        margin-bottom: 14px;
        box-shadow: 0 6px 16px rgba(245, 158, 11, 0.08);
    }

    /* Form submit button full width */
    div[data-testid="stForm"] button[kind="primary"] {
        border-radius: 10px;
        font-weight: 700;
        letter-spacing: 0.02em;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ─────────────────────── SESSION STATE / MANAGERS ──────────────────
def get_managers():
    if "schedule_mgr" not in st.session_state:
        st.session_state.schedule_mgr = ScheduleManager()
        st.session_state.study_mgr    = StudyPlanner()
        st.session_state.budget_mgr   = BudgetManager()
        st.session_state.task_mgr     = TaskManager()
        st.session_state.reminder_mgr = ReminderGoalManager()
        st.session_state.diary_mgr    = DiaryManager()
        st.session_state.notes_mgr    = NotesManager()
    return (
        st.session_state.schedule_mgr,
        st.session_state.study_mgr,
        st.session_state.budget_mgr,
        st.session_state.task_mgr,
        st.session_state.reminder_mgr,
        st.session_state.diary_mgr,
        st.session_state.notes_mgr,
    )

(
    schedule_mgr,
    study_mgr,
    budget_mgr,
    task_mgr,
    reminder_mgr,
    diary_mgr,
    notes_mgr,
) = get_managers()

def reload_all():
    schedule_mgr.load()
    study_mgr.load()
    budget_mgr.load()
    task_mgr.load()
    reminder_mgr.load()
    diary_mgr.load()
    notes_mgr.load()

# ──────────────────────────── SIDEBAR ──────────────────────────────
with st.sidebar:
    st.markdown(
        """
        <div style="display:flex; align-items:center; gap:10px; padding:6px 0 14px 0;">
            <div style="background:linear-gradient(135deg, #0284c7 0%, #38bdf8 100%); width:36px; height:36px; border-radius:10px; display:flex; align-items:center; justify-content:center; font-weight:900; color:#fff; font-size:1.1rem; box-shadow:0 0 15px rgba(56, 189, 248, 0.4);">⚡</div>
            <div>
                <div style="font-weight:800; font-size:1.15rem; color:#f8fafc; letter-spacing:-0.01em;">LifeSync</div>
                <div style="font-size:0.75rem; color:#94a3b8;">Personal Life OS</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    menu_option = st.radio(
        "Workspace",
        [
            "⚡ Daily Command Hub",
            "📖 Personal Diary & Mood",
            "💡 Notes & Scratchpad",
            "✅ Task Center",
            "🔔 Smart Reminders & Goals",
            "📅 Academic & Classes",
            "💰 Pocket Budget Tracker",
            "📂 Data Vault & Backups",
        ],
        index=0,
    )

    st.markdown("---")
    st.caption("Active Session Profile")
    st.markdown(
        """
        <div style="background:rgba(30, 41, 59, 0.6); padding:10px 14px; border-radius:10px; border:1px solid rgba(148, 163, 184, 0.12); font-size:0.83rem;">
            <div style="color:#f1f5f9; font-weight:700;">Jivesh Gupta</div>
            <div style="color:#94a3b8; font-size:0.75rem;">Reg No: 12410255 · CAP 460</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.write("")
    if st.button("🔄 Sync & Reload Data", use_container_width=True):
        reload_all()
        st.toast("Data synchronized successfully!", icon="✅")
        st.rerun()

# ════════════════════════════════════════════════════════════════════
#  VIEW 1 — DAILY COMMAND HUB
# ════════════════════════════════════════════════════════════════════
if menu_option == "⚡ Daily Command Hub":
    today = date.today()
    now_str = today.strftime("%A, %d %B %Y")

    # Hero Greeting Banner with Quick Stats
    st.markdown(
        f"""
        <div class="hero-container">
            <div class="hero-title">Good day, Jivesh.</div>
            <div class="hero-subtitle">Today is <strong>{now_str}</strong>. Here is your personal operational snapshot.</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # ── Interactive Quick Add Drawer (Top of Dashboard) ──
    with st.expander("⚡ Quick Capture Bar (Add Task / Jot Thought / Log Expense in 1 Click)", expanded=False):
        qtab_task, qtab_note, qtab_exp = st.tabs(["➕ Fast Task", "📝 Fast Note", "💸 Fast Expense"])
        with qtab_task:
            qc1, qc2, qc3 = st.columns([3, 1, 1])
            with qc1:
                fast_task_title = st.text_input("What needs to be done?", key="quick_task_input", placeholder="e.g. Finish Python assignment question 4")
            with qc2:
                fast_task_prio = st.selectbox("Priority", TaskItem.PRIORITIES, index=1, key="quick_task_prio")
            with qc3:
                st.write("")
                st.write("")
                if st.button("Add Task", key="btn_quick_task", type="primary", use_container_width=True):
                    if fast_task_title.strip():
                        task_mgr.tasks.append(
                            TaskItem(task_mgr._next_id(), fast_task_title.strip(), fast_task_prio, False, str(today))
                        )
                        task_mgr.save()
                        st.toast("Task added to list!", icon="🎯")
                        st.rerun()

        with qtab_note:
            nc1, nc2 = st.columns([4, 1])
            with nc1:
                fast_note_text = st.text_input("Quick thought or link:", key="quick_note_input", placeholder="e.g. Look up Python lambda map filter examples")
            with nc2:
                st.write("")
                st.write("")
                if st.button("Save Note", key="btn_quick_note", type="primary", use_container_width=True):
                    if fast_note_text.strip():
                        notes_mgr.notes.append(
                            NoteItem(notes_mgr._next_id(), "Quick Thought", fast_note_text.strip(), "Quick Thought", False)
                        )
                        notes_mgr.save()
                        st.toast("Note saved to Scratchpad!", icon="💡")
                        st.rerun()

        with qtab_exp:
            ec1, ec2, ec3 = st.columns([2, 2, 1])
            with ec1:
                fast_exp_amt = st.number_input("Amount (₹)", min_value=1.0, value=50.0, step=10.0, key="quick_exp_amt")
            with ec2:
                fast_exp_cat = st.selectbox("Category", TransactionItem.CATEGORIES, key="quick_exp_cat")
            with ec3:
                st.write("")
                st.write("")
                if st.button("Record", key="btn_quick_exp", type="primary", use_container_width=True):
                    budget_mgr.transactions.append(
                        TransactionItem(budget_mgr._next_id(), "Expense", fast_exp_cat, fast_exp_amt, str(today), "Fast log")
                    )
                    budget_mgr.save()
                    st.toast(f"₹{fast_exp_amt:.0f} recorded under {fast_exp_cat}!", icon="💸")
                    st.rerun()

    # ── Urgent Alerts (if any) ──
    overdue_or_today = []
    for r in reminder_mgr.reminders:
        try:
            ev_d = datetime.strptime(r.event_date, "%Y-%m-%d").date()
            diff = (ev_d - today).days
            if diff <= 0:
                overdue_or_today.append((r, diff))
        except Exception:
            pass

    if overdue_or_today:
        for r, diff in overdue_or_today:
            tag = "🚨 DUE TODAY" if diff == 0 else f"⚠️ OVERDUE by {abs(diff)}d"
            st.markdown(
                f"""
                <div class="urgent-box">
                    <strong>{tag}:</strong> {r.title} ({r.event_date}) &nbsp;—&nbsp; <span>{r.note or 'No extra notes'}</span>
                </div>
                """,
                unsafe_allow_html=True,
            )

    # ── Memory Flashback ──
    fb = diary_mgr.get_flashback()
    if fb:
        days_ago, entry = fb
        st.markdown(
            f"""
            <div class="flashback-box">
                <strong>💡 Memory Flashback ({days_ago} days ago on {entry.entry_date})</strong><br>
                <em>"{entry.title}"</em> · Felt {entry.mood} {entry.mood_emoji}<br>
                <div style="margin-top:6px; font-size:0.88rem; color:#cbd5e1;">{entry.content[:180]}...</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    # ── KPI Row ──
    total_tasks = len(task_mgr.tasks)
    open_tasks = sum(1 for t in task_mgr.tasks if not t.completed)
    done_tasks = total_tasks - open_tasks
    task_pct = int((done_tasks / total_tasks * 100)) if total_tasks > 0 else 100

    total_diary = len(diary_mgr.entries)
    pinned_notes = sum(1 for n in notes_mgr.notes if n.is_pinned)
    inc, exp, bal = budget_mgr.calculate_balance()

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown(
            f"""
            <div class="kpi-card">
                <div class="kpi-label">Active Tasks</div>
                <div class="kpi-val">{open_tasks}</div>
                <div class="kpi-foot">{done_tasks} done <span>({task_pct}%)</span></div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with col2:
        st.markdown(
            f"""
            <div class="kpi-card">
                <div class="kpi-label">Journal Entries</div>
                <div class="kpi-val">{total_diary}</div>
                <div class="kpi-foot">Days logged & reflected</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with col3:
        st.markdown(
            f"""
            <div class="kpi-card">
                <div class="kpi-label">Pinned Notes</div>
                <div class="kpi-val">{pinned_notes}</div>
                <div class="kpi-foot">{len(notes_mgr.notes)} total quick ideas</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with col4:
        bal_color = "#4ade80" if bal >= 0 else "#f87171"
        st.markdown(
            f"""
            <div class="kpi-card">
                <div class="kpi-label">Net Pocket Balance</div>
                <div class="kpi-val" style="color:{bal_color};">₹{bal:,.0f}</div>
                <div class="kpi-foot">In ₹{inc:,.0f} · Out ₹{exp:,.0f}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.write("")
    st.write("")

    # ── Main 2-Column Split: Focus Board & Quick Insights ──
    grid_left, grid_right = st.columns([1.1, 0.9])

    with grid_left:
        st.markdown("### 🎯 Priority Focus Tasks")
        if not task_mgr.tasks:
            st.info("No tasks logged yet. Use the Fast Task bar above to add one!")
        else:
            prio_order = {"High": 1, "Medium": 2, "Low": 3}
            pending_list = [t for t in task_mgr.tasks if not t.completed]
            sorted_pending = sorted(pending_list, key=lambda t: prio_order.get(t.priority, 2))

            if not sorted_pending:
                st.success("🎉 All tasks completed! Relax or plan something new.")
            else:
                for t in sorted_pending[:6]:
                    pill_class = f"pill-{t.priority.lower()}"
                    t_col1, t_col2, t_col3 = st.columns([0.1, 0.75, 0.15])
                    with t_col1:
                        if st.button("✔", key=f"dash_done_{t.item_id}", help="Mark Complete"):
                            t.completed = True
                            task_mgr.save()
                            st.toast(f"Completed: {t.title}", icon="✅")
                            st.rerun()
                    with t_col2:
                        due_txt = f"📅 {t.due_date}" if t.due_date else ""
                        st.markdown(
                            f"""
                            <div style="padding-top:4px;">
                                <span class="task-title-open">{t.title}</span>
                                &nbsp;<span class="pill {pill_class}">{t.priority}</span>
                                <span style="font-size:0.75rem; color:#94a3b8; margin-left:6px;">{due_txt}</span>
                            </div>
                            """,
                            unsafe_allow_html=True,
                        )
                    with t_col3:
                        if st.button("🗑️", key=f"dash_del_{t.item_id}", help="Delete"):
                            task_mgr.tasks = [x for x in task_mgr.tasks if x.item_id != t.item_id]
                            task_mgr.save()
                            st.rerun()

        st.markdown("---")
        st.markdown("### 📌 Pinned Scratchpad Notes")
        pinned = [n for n in notes_mgr.notes if n.is_pinned]
        if not pinned:
            st.caption("No pinned notes yet. Pin your top thoughts or formulas in 'Notes & Scratchpad'!")
        else:
            for n in pinned[:3]:
                st.markdown(
                    f"""
                    <div class="note-card-pinned">
                        <div style="display:flex; justify-content:space-between; align-items:center;">
                            <strong style="color:#f8fafc; font-size:0.95rem;">📌 {n.title}</strong>
                            <span class="pill pill-due">{n.category}</span>
                        </div>
                        <div style="margin-top:8px; font-size:0.88rem; color:#cbd5e1; white-space: pre-wrap;">{n.content}</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

    with grid_right:
        st.markdown("### 📖 Latest Reflection")
        if not diary_mgr.entries:
            st.markdown(
                """
                <div class="surface-card">
                    <div style="color:#94a3b8; font-size:0.9rem;">You haven't written in your personal journal yet today. Take 2 minutes to jot down your mood and daily story!</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
        else:
            latest_entry = sorted(diary_mgr.entries, key=lambda x: x.entry_date, reverse=True)[0]
            tag_badges = "".join([f"<span class='pill pill-due' style='margin-right:4px;'>#{t}</span>" for t in latest_entry.tags])
            st.markdown(
                f"""
                <div class="surface-card">
                    <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:8px;">
                        <span style="font-weight:700; color:#f8fafc; font-size:1.05rem;">{latest_entry.title}</span>
                        <span class="pill pill-mood">{latest_entry.mood} {latest_entry.mood_emoji}</span>
                    </div>
                    <div style="font-size:0.78rem; color:#94a3b8; margin-bottom:10px;">📅 {latest_entry.entry_date} &nbsp; {tag_badges}</div>
                    <div style="font-size:0.9rem; color:#e2e8f0; line-height:1.5;">{latest_entry.content[:240]}{'...' if len(latest_entry.content) > 240 else ''}</div>
                    {f"<div style='margin-top:10px; font-size:0.83rem; color:#38bdf8;'>✨ <strong>Grateful:</strong> {latest_entry.gratitude}</div>" if latest_entry.gratitude else ""}
                </div>
                """,
                unsafe_allow_html=True,
            )

        st.markdown("### 🎯 Ambitions & Habits")
        if not reminder_mgr.goals:
            st.caption("No habits or goals set yet. Set a goal in Reminders & Goals!")
        else:
            for g in reminder_mgr.goals[:3]:
                st.write(f"**{g.title}** ({g.progress}%)")
                st.progress(g.progress / 100.0)

# ════════════════════════════════════════════════════════════════════
#  VIEW 2 — PERSONAL DIARY & MOOD
# ════════════════════════════════════════════════════════════════════
elif menu_option == "📖 Personal Diary & Mood":
    st.title("📖 Personal Journal & Mood Sanctuary")
    st.caption("A private, secure log of your daily experiences, personal growth, and gratitude.")

    dtab_view, dtab_write, dtab_analytics = st.tabs(["📜 Read Journal Entries", "✍️ Write Today's Entry", "📊 Mood Trends"])

    with dtab_view:
        search_col, filter_col = st.columns([2, 1])
        with search_col:
            d_query = st.text_input("🔍 Search journal by words, thoughts, or tags:", placeholder="e.g. productive, friends, coding...")
        with filter_col:
            d_mood_filter = st.selectbox("Filter by Mood:", ["All Moods"] + list(DiaryEntry.MOODS.keys()))

        entries = sorted(diary_mgr.entries, key=lambda x: x.entry_date, reverse=True)
        if d_mood_filter != "All Moods":
            entries = [e for e in entries if e.mood == d_mood_filter]
        if d_query.strip():
            kw = d_query.strip().lower()
            entries = [
                e for e in entries
                if kw in e.title.lower() or kw in e.content.lower() or any(kw in t.lower() for t in e.tags)
            ]

        if not entries:
            st.info("No journal entries found matching your query. Write your reflections in the next tab!")
        else:
            for e in entries:
                tag_html = " ".join([f"<span class='pill pill-due'>#{t}</span>" for t in e.tags])
                with st.expander(f"📅 {e.entry_date} · {e.mood} {e.mood_emoji} — {e.title}", expanded=True):
                    st.markdown(
                        f"""
                        <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:12px;">
                            <span class="pill pill-mood">{e.mood} {e.mood_emoji}</span>
                            <div>{tag_html}</div>
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )
                    st.markdown(f"#### {e.title}")
                    st.markdown(f"<div style='font-size:0.95rem; line-height:1.6; color:#f1f5f9; white-space:pre-wrap;'>{e.content}</div>", unsafe_allow_html=True)
                    if e.gratitude:
                        st.markdown(f"<div style='margin-top:12px; padding:10px 14px; background:rgba(56, 189, 248, 0.1); border-left:3px solid #38bdf8; border-radius:6px; color:#bae6fd;'>✨ <strong>Grateful for:</strong> {e.gratitude}</div>", unsafe_allow_html=True)

                    st.write("")
                    c_spacer, c_btn = st.columns([8, 2])
                    with c_btn:
                        if st.button("🗑️ Delete Entry", key=f"del_entry_{e.item_id}", type="secondary", use_container_width=True):
                            diary_mgr.entries = [x for x in diary_mgr.entries if x.item_id != e.item_id]
                            diary_mgr.save()
                            StorageManager.log_activity(f"Deleted diary ID {e.item_id}")
                            st.toast("Entry deleted.", icon="🗑️")
                            st.rerun()

    with dtab_write:
        st.subheader("Compose Today's Reflection")
        with st.form("diary_compose_form", clear_on_submit=True):
            r1c1, r1c2 = st.columns(2)
            with r1c1:
                e_date = st.date_input("Date", value=date.today())
                e_title = st.text_input("Entry Title *", placeholder="e.g. A breakthrough in my Python code")
            with r1c2:
                mood_items = [f"{k} {v}" for k, v in DiaryEntry.MOODS.items()]
                e_mood_choice = st.selectbox("How did you feel today?", mood_items, index=1)
                selected_mood = e_mood_choice.split()[0]
                for k in DiaryEntry.MOODS:
                    if k.startswith(selected_mood):
                        selected_mood = k
                        break
                e_tags = st.text_input("Tags (comma-separated)", placeholder="e.g. study, reflections, growth")

            e_content = st.text_area(
                "Dear Diary (Write your story, lessons learned, or feelings) *",
                placeholder="Today was productive. I took time to review my goals, worked through difficult problems...",
                height=200,
            )
            e_gratitude = st.text_input(
                "✨ Gratitude Spot (Name 1 person, thing, or moment you are thankful for):",
                placeholder="e.g. Getting time to learn, family support, clear weather",
            )

            if st.form_submit_button("💾 Save to Private Journal", type="primary", use_container_width=True):
                if not e_title.strip() or not e_content.strip():
                    st.error("Please provide both a Title and Content.")
                else:
                    tags_parsed = [t.strip() for t in e_tags.split(",") if t.strip()]
                    diary_mgr.entries.append(
                        DiaryEntry(
                            item_id=diary_mgr._next_id(),
                            entry_date=str(e_date),
                            title=e_title.strip(),
                            content=e_content.strip(),
                            mood=selected_mood,
                            gratitude=e_gratitude.strip(),
                            tags=tags_parsed,
                        )
                    )
                    diary_mgr.save()
                    StorageManager.log_activity(f"Diary: Added '{e_title}' [{selected_mood}]")
                    st.toast("Journal entry saved successfully!", icon="📖")
                    st.rerun()

    with dtab_analytics:
        st.subheader("Your Emotional Wellness Trends")
        if not diary_mgr.entries:
            st.info("Write a few journal entries to visualize your mood patterns over time.")
        else:
            mood_tally = {}
            for e in diary_mgr.entries:
                label = f"{e.mood} {e.mood_emoji}"
                mood_tally[label] = mood_tally.get(label, 0) + 1
            m_df = pd.DataFrame(list(mood_tally.items()), columns=["Mood", "Frequency"]).set_index("Mood")
            st.bar_chart(m_df)

# ════════════════════════════════════════════════════════════════════
#  VIEW 3 — QUICK NOTES & SCRATCHPAD
# ════════════════════════════════════════════════════════════════════
elif menu_option == "💡 Notes & Scratchpad":
    st.title("💡 Quick Notes & Idea Scratchpad")
    st.caption("Capture fleeting ideas, paste code snippets, or store study links.")

    n_view, n_compose = st.tabs(["📋 All Saved Notes", "➕ Create New Note"])

    with n_view:
        nc1, nc2 = st.columns([2, 1])
        with nc1:
            n_search = st.text_input("🔍 Search notes by keyword:", placeholder="Search title or text...")
        with nc2:
            n_cat_filter = st.selectbox("Category filter:", ["All"] + NoteItem.CATEGORIES)

        filtered_notes = sorted(notes_mgr.notes, key=lambda x: (not x.is_pinned, x.updated_at), reverse=False)
        if n_cat_filter != "All":
            filtered_notes = [n for n in filtered_notes if n.category.lower() == n_cat_filter.lower()]
        if n_search.strip():
            kw = n_search.strip().lower()
            filtered_notes = [n for n in filtered_notes if kw in n.title.lower() or kw in n.content.lower()]

        if not filtered_notes:
            st.info("No notes found matching your filter.")
        else:
            for note in filtered_notes:
                card_style = "note-card-pinned" if note.is_pinned else "note-card"
                pin_icon = "📌 PINNED" if note.is_pinned else "📍"

                st.markdown(
                    f"""
                    <div class="{card_style}">
                        <div style="display:flex; justify-content:space-between; align-items:center;">
                            <strong style="color:#f8fafc; font-size:1.02rem;">{pin_icon} {note.title}</strong>
                            <span class="pill pill-due">{note.category}</span>
                        </div>
                        <div style="font-size:0.75rem; color:#94a3b8; margin: 4px 0 10px 0;">Updated: {note.updated_at}</div>
                        <div style="font-size:0.92rem; color:#e2e8f0; white-space:pre-wrap; line-height:1.5;">{note.content}</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

                b1, b2, b_space = st.columns([1, 1, 5])
                with b1:
                    lbl = "Unpin" if note.is_pinned else "📌 Pin to Top"
                    if st.button(lbl, key=f"note_pin_{note.item_id}"):
                        note.is_pinned = not note.is_pinned
                        notes_mgr.save()
                        st.rerun()
                with b2:
                    if st.button("🗑️ Delete", key=f"note_del_{note.item_id}"):
                        notes_mgr.notes = [x for x in notes_mgr.notes if x.item_id != note.item_id]
                        notes_mgr.save()
                        StorageManager.log_activity(f"Deleted note ID {note.item_id}")
                        st.toast("Note deleted.", icon="🗑️")
                        st.rerun()
                st.write("")

    with n_compose:
        st.subheader("Add a Note / Clipboard Item")
        with st.form("form_create_note", clear_on_submit=True):
            nt_t = st.text_input("Note Title *", placeholder="e.g. Python regex patterns / Book recommendation")
            nt_c = st.selectbox("Category", NoteItem.CATEGORIES)
            nt_body = st.text_area("Note Content *", placeholder="Paste links, thoughts, formulas, or code here...", height=180)
            nt_pin = st.checkbox("Pin this note to the top of your list")

            if st.form_submit_button("💾 Save Note", type="primary", use_container_width=True):
                if not nt_t.strip() or not nt_body.strip():
                    st.error("Please enter a Title and Content.")
                else:
                    notes_mgr.notes.append(
                        NoteItem(
                            item_id=notes_mgr._next_id(),
                            title=nt_t.strip(),
                            content=nt_body.strip(),
                            category=nt_c,
                            is_pinned=nt_pin,
                            updated_at=datetime.now().strftime("%Y-%m-%d %H:%M"),
                        )
                    )
                    notes_mgr.save()
                    StorageManager.log_activity(f"Notes: Created '{nt_t}'")
                    st.toast("Note saved!", icon="💡")
                    st.rerun()

# ════════════════════════════════════════════════════════════════════
#  VIEW 4 — TASK CENTER
# ════════════════════════════════════════════════════════════════════
elif menu_option == "✅ Task Center":
    st.title("✅ Task & To-Do Command Center")
    st.caption("Organize your responsibilities by priority and deadline.")

    tot = len(task_mgr.tasks)
    done = sum(1 for t in task_mgr.tasks if t.completed)
    open_count = tot - done
    pct = (done / tot) if tot > 0 else 0.0

    p_col1, p_col2 = st.columns([4, 1])
    with p_col1:
        st.markdown(f"**Completion Rate:** {done} / {tot} finished ({int(pct*100)}%)")
        st.progress(pct)
    with p_col2:
        st.metric("Open Tasks", open_count)

    st.markdown("---")
    t_list_tab, t_add_tab = st.tabs(["📋 My Tasks", "➕ Create Task"])

    with t_list_tab:
        if not task_mgr.tasks:
            st.info("No tasks registered yet. Add one in the Create Task tab!")
        else:
            filter_choice = st.radio("Show:", ["All Tasks", "Open Only", "Completed Only"], horizontal=True)
            shown_tasks = task_mgr.tasks
            if filter_choice == "Open Only":
                shown_tasks = [t for t in task_mgr.tasks if not t.completed]
            elif filter_choice == "Completed Only":
                shown_tasks = [t for t in task_mgr.tasks if t.completed]

            prio_weights = {"High": 1, "Medium": 2, "Low": 3}
            shown_tasks = sorted(shown_tasks, key=lambda t: (t.completed, prio_weights.get(t.priority, 2)))

            for task in shown_tasks:
                pill_class = f"pill-{task.priority.lower()}"
                row_col1, row_col2, row_col3 = st.columns([1, 8, 1])

                with row_col1:
                    is_checked = st.checkbox("", value=task.completed, key=f"t_chk_{task.item_id}")
                    if is_checked != task.completed:
                        task.completed = is_checked
                        task_mgr.save()
                        st.rerun()

                with row_col2:
                    cls_name = "task-title-done" if task.completed else "task-title-open"
                    due_info = f"&nbsp;📅 `{task.due_date}`" if task.due_date else ""
                    st.markdown(
                        f"""
                        <div style="padding-top:2px;">
                            <span class="{cls_name}">{task.title}</span>
                            &nbsp;<span class="pill {pill_class}">{task.priority}</span>
                            <span style="font-size:0.75rem; color:#94a3b8; margin-left:6px;">{due_info}</span>
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )

                with row_col3:
                    if st.button("🗑️", key=f"del_task_btn_{task.item_id}"):
                        task_mgr.tasks = [x for x in task_mgr.tasks if x.item_id != task.item_id]
                        task_mgr.save()
                        StorageManager.log_activity(f"Deleted task ID {task.item_id}")
                        st.rerun()

    with t_add_tab:
        st.subheader("Add a Task to Your Schedule")
        with st.form("create_task_form", clear_on_submit=True):
            tk_t = st.text_input("Task Title / Description *", placeholder="e.g. Study for CAP 460 end-term exam")
            tk_p = st.selectbox("Priority Level", TaskItem.PRIORITIES, index=1)
            tk_has_due = st.checkbox("Set a deadline date")
            tk_d = st.date_input("Deadline", min_value=date.today()) if tk_has_due else None

            if st.form_submit_button("➕ Create Task", type="primary", use_container_width=True):
                if not tk_t.strip():
                    st.error("Please enter a task title.")
                else:
                    task_mgr.tasks.append(
                        TaskItem(
                            item_id=task_mgr._next_id(),
                            title=tk_t.strip(),
                            priority=tk_p,
                            completed=False,
                            due_date=str(tk_d) if tk_has_due else "",
                        )
                    )
                    task_mgr.save()
                    StorageManager.log_activity(f"Added task '{tk_t}'")
                    st.toast("Task added!", icon="🎯")
                    st.rerun()

# ════════════════════════════════════════════════════════════════════
#  VIEW 5 — SMART REMINDERS & GOALS
# ════════════════════════════════════════════════════════════════════
elif menu_option == "🔔 Smart Reminders & Goals":
    st.title("🔔 Smart Reminders & Personal Ambitions")
    st.caption("Track recurring dates, critical milestones, and habit progress.")

    sub_nav = st.radio("Focus on:", ["🔔 Important Reminders", "🎯 Personal Goals & Habits"], horizontal=True)

    if sub_nav == "🔔 Important Reminders":
        rt1, rt2 = st.tabs(["📋 Active Reminders", "➕ Set Reminder"])
        with rt1:
            if not reminder_mgr.reminders:
                st.info("No reminders configured.")
            else:
                today = date.today()
                for r in sorted(reminder_mgr.reminders, key=lambda x: x.event_date):
                    try:
                        ev_d = datetime.strptime(r.event_date, "%Y-%m-%d").date()
                        delta = (ev_d - today).days
                        if delta == 0:
                            badge_html = "<span class='pill pill-high'>🚨 TODAY!</span>"
                        elif delta > 0:
                            badge_html = f"<span class='pill pill-due'>⏳ in {delta} days</span>"
                        else:
                            badge_html = f"<span class='pill pill-due'>Passed ({abs(delta)}d ago)</span>"
                    except Exception:
                        badge_html = ""

                    rc1, rc2 = st.columns([9, 1])
                    with rc1:
                        st.markdown(
                            f"""
                            <div class="surface-card">
                                <div style="display:flex; justify-content:space-between;">
                                    <strong>📌 {r.title}</strong>
                                    <div>{badge_html}</div>
                                </div>
                                <div style="font-size:0.8rem; color:#94a3b8; margin-top:4px;">Date: {r.event_date}</div>
                                {f"<div style='font-size:0.88rem; color:#cbd5e1; margin-top:6px;'>Notes: {r.note}</div>" if r.note else ""}
                            </div>
                            """,
                            unsafe_allow_html=True,
                        )
                    with rc2:
                        if st.button("🗑️", key=f"rem_del_{r.item_id}"):
                            reminder_mgr.reminders = [x for x in reminder_mgr.reminders if x.item_id != r.item_id]
                            reminder_mgr.save_reminders()
                            StorageManager.log_activity(f"Deleted reminder ID {r.item_id}")
                            st.rerun()

        with rt2:
            st.subheader("Set an Event Reminder")
            with st.form("add_reminder_form", clear_on_submit=True):
                rm_title = st.text_input("Event Title *", placeholder="e.g. Electricity bill renewal / Mom's Birthday")
                rm_date = st.date_input("Event Date", min_value=date.today())
                rm_notes = st.text_area("Details / Notes", placeholder="Venue, link, gift ideas...")

                if st.form_submit_button("💾 Save Reminder", type="primary", use_container_width=True):
                    if not rm_title.strip():
                        st.error("Please enter a title.")
                    else:
                        reminder_mgr.reminders.append(
                            ReminderItem(reminder_mgr._next_reminder_id(), rm_title.strip(), str(rm_date), rm_notes.strip())
                        )
                        reminder_mgr.save_reminders()
                        StorageManager.log_activity(f"Added reminder '{rm_title}'")
                        st.toast("Reminder configured!", icon="🔔")
                        st.rerun()

    else:
        gt1, gt2 = st.tabs(["🎯 Track Goals", "➕ Set New Ambition"])
        with gt1:
            if not reminder_mgr.goals:
                st.info("No personal goals registered yet.")
            else:
                for g in reminder_mgr.goals:
                    with st.expander(f"🎯 {g.title} — Progress: {g.progress}% [{g.status}]", expanded=True):
                        st.markdown(f"**Target Date:** `{g.target_date}`")
                        st.progress(g.progress / 100.0)

                        sc1, sc2 = st.columns([8, 2])
                        with sc1:
                            new_val = st.slider("Update Progress (%)", 0, 100, g.progress, key=f"goal_val_{g.item_id}")
                            if new_val != g.progress:
                                g.progress = new_val
                                g.status = "Completed" if new_val == 100 else "In Progress"
                                reminder_mgr.save_goals()
                                st.rerun()
                        with sc2:
                            st.write("")
                            if st.button("🗑️ Remove", key=f"goal_del_{g.item_id}", type="secondary", use_container_width=True):
                                reminder_mgr.goals = [x for x in reminder_mgr.goals if x.item_id != g.item_id]
                                reminder_mgr.save_goals()
                                st.rerun()

        with gt2:
            st.subheader("Set a Personal Growth Target")
            with st.form("set_goal_form", clear_on_submit=True):
                gl_title = st.text_input("Goal Title *", placeholder="e.g. Read 20 pages daily / Exercise 4x a week")
                gl_target = st.date_input("Target Date", min_value=date.today())
                gl_initial = st.slider("Current Progress (%)", 0, 100, 0)

                if st.form_submit_button("🎯 Set Goal", type="primary", use_container_width=True):
                    if not gl_title.strip():
                        st.error("Please enter a title.")
                    else:
                        reminder_mgr.goals.append(
                            GoalItem(
                                item_id=reminder_mgr._next_goal_id(),
                                title=gl_title.strip(),
                                target_date=str(gl_target),
                                progress=gl_initial,
                                status="Completed" if gl_initial == 100 else "In Progress",
                            )
                        )
                        reminder_mgr.save_goals()
                        st.toast("Goal created!", icon="🎯")
                        st.rerun()

# ════════════════════════════════════════════════════════════════════
#  VIEW 6 — ACADEMIC & CLASSES
# ════════════════════════════════════════════════════════════════════
elif menu_option == "📅 Academic & Classes":
    st.title("📅 Academic Hub & Timetable")
    st.caption("Class timetable, homework deadlines, and exam schedules.")

    acad_tab = st.radio("Section:", ["Class Timetable", "Course Assignments", "Exams"], horizontal=True)

    if acad_tab == "Class Timetable":
        c_filter = st.selectbox("Filter Day:", ["All Days"] + ScheduleItem.DAYS)
        classes = schedule_mgr.items
        if c_filter != "All Days":
            classes = [c for c in classes if c.day.lower() == c_filter.lower()]

        if not classes:
            st.info("No classes found.")
        else:
            day_order = {d: i for i, d in enumerate(ScheduleItem.DAYS)}
            df = pd.DataFrame([c.to_dict() for c in classes])
            df["_rank"] = df["day"].map(day_order)
            df = df.sort_values(["_rank", "start_time"]).drop(columns=["_rank"])
            st.dataframe(
                df[["id", "day", "subject", "start_time", "end_time", "room", "instructor"]].rename(
                    columns={"id": "ID", "day": "Day", "subject": "Course", "start_time": "From", "end_time": "To"}
                ),
                use_container_width=True, hide_index=True,
            )

        with st.expander("➕ Add Class Entry"):
            with st.form("form_add_class_acad", clear_on_submit=True):
                cc1, cc2 = st.columns(2)
                with cc1:
                    cs_day = st.selectbox("Day", ScheduleItem.DAYS)
                    cs_subj = st.text_input("Course Name *", placeholder="e.g. CAP 460 Python")
                    cs_from = st.text_input("Start Time *", placeholder="09:00 AM")
                with cc2:
                    cs_to = st.text_input("End Time *", placeholder="10:00 AM")
                    cs_rm = st.text_input("Room / Venue", placeholder="Room 302")
                    cs_inst = st.text_input("Instructor", placeholder="Mrs. Isha Bhatt")

                if st.form_submit_button("Save Class", type="primary"):
                    if cs_subj and cs_from and cs_to:
                        schedule_mgr.items.append(
                            ScheduleItem(schedule_mgr._next_id(), cs_day, cs_subj.strip(), cs_from.strip(), cs_to.strip(), cs_rm.strip(), cs_inst.strip())
                        )
                        schedule_mgr.save()
                        st.toast("Class added!", icon="📅")
                        st.rerun()

    elif acad_tab == "Course Assignments":
        if not study_mgr.assignments:
            st.info("No assignments recorded.")
        else:
            for a in sorted(study_mgr.assignments, key=lambda x: x.due_date):
                status_icon = "✅" if a.status == "Completed" else "⏳"
                st.write(f"{status_icon} **{a.subject}**: {a.title} · Due: `{a.due_date}` — Status: `{a.status}`")

        with st.expander("➕ Add Assignment"):
            with st.form("add_asgn_acad", clear_on_submit=True):
                as_s = st.text_input("Subject *")
                as_t = st.text_input("Title *")
                as_d = st.date_input("Due Date")
                if st.form_submit_button("Save Assignment"):
                    if as_s and as_t:
                        study_mgr.assignments.append(
                            AssignmentItem(study_mgr._next_assignment_id(), as_s.strip(), as_t.strip(), str(as_d), "Pending")
                        )
                        study_mgr.save_assignments()
                        st.toast("Assignment logged!", icon="📚")
                        st.rerun()

    else:
        if not study_mgr.exams:
            st.info("No exams recorded.")
        else:
            edf = pd.DataFrame([e.to_dict() for e in study_mgr.exams]).sort_values("exam_date")
            st.dataframe(edf, use_container_width=True, hide_index=True)

        with st.expander("➕ Add Exam"):
            with st.form("add_exam_acad", clear_on_submit=True):
                ex_s = st.text_input("Course *")
                ex_d = st.date_input("Date")
                ex_t = st.text_input("Time *", placeholder="10:00 AM - 01:00 PM")
                ex_v = st.text_input("Venue", placeholder="Hall A")
                if st.form_submit_button("Save Exam"):
                    if ex_s and ex_t:
                        study_mgr.exams.append(
                            ExamItem(study_mgr._next_exam_id(), ex_s.strip(), str(ex_d), ex_t.strip(), ex_v.strip() or "TBD", "All Units")
                        )
                        study_mgr.save_exams()
                        st.toast("Exam scheduled!", icon="📝")
                        st.rerun()

# ════════════════════════════════════════════════════════════════════
#  VIEW 7 — POCKET BUDGET TRACKER
# ════════════════════════════════════════════════════════════════════
elif menu_option == "💰 Pocket Budget Tracker":
    st.title("💰 Pocket Budget & Financial Health")
    st.caption("Track daily spending, allowances, and export CSV logs.")

    inc, exp, bal = budget_mgr.calculate_balance()
    b1, b2, b3 = st.columns(3)
    b1.metric("Total Income", f"₹{inc:,.2f}")
    b2.metric("Total Expenses", f"₹{exp:,.2f}", delta=f"-₹{exp:,.2f}" if exp > 0 else "₹0", delta_color="inverse")
    b3.metric("Net Balance", f"₹{bal:,.2f}", delta="Surplus" if bal >= 0 else "Deficit")

    st.markdown("---")
    tab_history, tab_record, tab_analytics = st.tabs(["📜 Transaction Ledger", "➕ Log Transaction", "📊 Spending Insights"])

    with tab_history:
        if not budget_mgr.transactions:
            st.info("No transaction history.")
        else:
            tdf = pd.DataFrame([t.to_dict() for t in budget_mgr.transactions]).sort_values(by="date", ascending=False)
            st.dataframe(tdf, use_container_width=True, hide_index=True)

            if st.button("📥 Export CSV Financial Ledger", type="primary"):
                budget_mgr.export_csv_report()
                csv_path = os.path.join(REPORTS_DIR, "expenses_report.csv")
                with open(csv_path, "r", encoding="utf-8") as f:
                    st.download_button("⬇️ Download expenses_report.csv", f.read(), "expenses_report.csv", "text/csv")

    with tab_record:
        st.subheader("Record Income or Expense")
        with st.form("record_txn_form", clear_on_submit=True):
            ttype = st.selectbox("Type", ["Expense", "Income"])
            rc1, rc2 = st.columns(2)
            with rc1:
                tcat = st.selectbox("Category", TransactionItem.CATEGORIES) if ttype == "Expense" else st.text_input("Source", "Allowance")
                tamt = st.number_input("Amount (₹)", min_value=1.0, value=100.0, step=20.0)
            with rc2:
                tdate = st.date_input("Date", value=date.today())
                tnote = st.text_input("Note / Description", placeholder="e.g. Lunch with friends")

            if st.form_submit_button("💾 Save Transaction", type="primary", use_container_width=True):
                budget_mgr.transactions.append(
                    TransactionItem(budget_mgr._next_id(), ttype, str(tcat).strip(), tamt, str(tdate), str(tnote).strip())
                )
                budget_mgr.save()
                st.toast(f"{ttype} of ₹{tamt:.0f} recorded!", icon="💰")
                st.rerun()

    with tab_analytics:
        st.subheader("Category Breakdown")
        cat_map = {}
        for t in budget_mgr.transactions:
            if t.t_type.lower() == "expense":
                cat_map[t.category] = cat_map.get(t.category, 0.0) + t.amount

        if not cat_map:
            st.info("No expenses recorded yet to analyze.")
        else:
            cdf = pd.DataFrame(list(cat_map.items()), columns=["Category", "Amount"]).set_index("Category")
            st.bar_chart(cdf)

# ════════════════════════════════════════════════════════════════════
#  VIEW 8 — DATA VAULT & BACKUPS
# ════════════════════════════════════════════════════════════════════
elif menu_option == "📂 Data Vault & Backups":
    st.title("📂 Data Vault, Backups & System Logs")
    st.caption("Protect your diary and notes with full binary (.bak) snapshots.")

    vtab1, vtab2 = st.tabs(["💾 Binary Backups (.bak)", "📜 Real-Time Audit Logs"])

    with vtab1:
        st.subheader("Create Backup Archive")
        st.write("Generates a single encrypted binary snapshot containing all diary entries, notes, and task data.")
        if st.button("📦 Pack Data Archive Now", type="primary", use_container_width=True):
            b_path = StorageManager.create_binary_backup()
            with open(b_path, "rb") as bf:
                st.download_button(
                    label="⬇️ Download Backup File",
                    data=bf.read(),
                    file_name=os.path.basename(b_path),
                    mime="application/octet-stream",
                )
            st.success(f"Backup packed: `{os.path.basename(b_path)}`")

        st.markdown("---")
        st.subheader("Restore from Backup Archive")
        baks = StorageManager.list_backups()
        if not baks:
            st.info("No backup files present in the backups/ folder.")
        else:
            sel_b = st.selectbox("Select backup to restore:", baks)
            if st.button("🔄 Overwrite & Restore from Backup", type="secondary"):
                full_path = os.path.join(BACKUP_DIR, sel_b)
                StorageManager.restore_binary_backup(full_path)
                reload_all()
                st.toast("Restored successfully!", icon="✅")
                st.rerun()

    with vtab2:
        st.subheader("System Activity Text Logs")
        logs = StorageManager.read_activity_log(max_lines=60)
        st.text_area("Audit Log Output (most recent first):", "".join(reversed(logs)) if logs else "No logs recorded.", height=350)
