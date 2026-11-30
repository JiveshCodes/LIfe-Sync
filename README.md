# LifeSync – Personal Life Management System & Digital Journal

**Release:** Version 1.2 (Interactive Desktop GUI & Full Form Inputs)  
**Course:** CAP 460 – Basics of Python  
**Author:** Jivesh Gupta (Reg. No: 12410255)  
**Supervisor:** Mrs. Isha Bhatt, School of Computer Applications, Lovely Professional University  

---

## 📌 Project Overview (v1.2)
**LifeSync** is a unified personal life operating system, daily journal, and routine companion. It integrates personal reflection, spontaneous scratchpad notes, to-dos, academic timetables, and financial management into one local-first Python application.

Available in four interfaces:
1. **Interactive Web Application (Streamlit)** (`app.py`) with glassmorphic cards, quick-capture bar, and mood trends.
2. **Native Modern Desktop GUI (CustomTkinter)** (`gui.py`) with customizable themes (Dark/Light), sidebar navigation, 8 interactive views with full input forms, and local window frames.
3. **Interactive CLI Menu** (`main.py`) for standard console execution.
4. **Google Colab Notebook** (`LifeSync_CAP460.ipynb`) for cloud evaluation.

---

## 🚀 Key Features (v1.0)

1. **Personal Diary & Reflection Journal:**
   - Daily reflection entries with custom tags and mood tracking (`🌟 Great`, `⚡ Productive`, `🌿 Calm`, etc.).
   - Gratitude prompt for mindful daily habits.
   - **On This Day (Memory Flashback):** Recalls entries written exactly 7, 14, 30, or 365 days ago.

2. **Quick Notes & Brain-Dump Scratchpad:**
   - Categorized quick thoughts, study snippets, links, and clipboard items.
   - **Pin to Top:** Keep critical notes anchored at the top of your workspace.

3. **Smart Reminders & Ambitions:**
   - Important date countdowns with urgent alerts for events due today or overdue.
   - Personal goal progress tracking with interactive completion percentages.

4. **Task Management (To-Do List):**
   - High, Medium, Low priority ratings, deadlines, and one-click completion toggle.

5. **Class Timetable & Study Planner:**
   - Weekly lecture schedule, room/instructor records, homework deadlines, and exam schedules.

6. **Budget & Pocket Money Management:**
   - Track categorized daily spending, income allowances, and balance calculations.
   - Export structured CSV financial reports.

7. **Data Vault & Binary Backups:**
   - Full `.bak` binary archive packing (`rb`/`wb`) and 1-click restore.

---

## 📂 Project Architecture

```
LifeSync/
│
├── main.py                     # Main console interactive entry point
├── test_lifesync.py            # Automated unit test suite
├── README.md                   # Project documentation
│
├── models/                     # OOP Data Entities
│   ├── __init__.py
│   └── entities.py             # Classes: ScheduleItem, TaskItem, TransactionItem, etc.
│
├── modules/                    # Application Core Modules
│   ├── __init__.py
│   ├── storage.py              # File handling: JSON, CSV, Text logs, and Binary backup/restore
│   ├── helpers.py              # CLI banners, validation, and input helpers
│   ├── schedule_manager.py     # Class timetable operations
│   ├── study_planner.py        # Assignments and Exam schedule operations
│   ├── budget_manager.py       # Income, expenses, balance, and CSV exports
│   ├── task_manager.py         # Daily to-do tasks and priority handling
│   ├── reminder_manager.py     # Reminders and personal goals tracker
│   └── report_manager.py       # Dashboard reports and backup management
│
├── data/                       # JSON persistent records
│   ├── schedule.json
│   ├── assignments.json
│   ├── exams.json
│   ├── transactions.json
│   ├── tasks.json
│   ├── reminders.json
│   └── goals.json
│
├── reports/                    # Exported CSV reports
├── logs/                       # Activity text logs
└── backups/                    # Binary backup files (.bak)
```

---

## 🛠️ Python Concepts Demonstrated

- **OOP (Object-Oriented Programming):** Modular classes, encapsulation, constructor methods, and dictionary serialization.
- **Data Structures:** Lists, dictionaries, tuples (balance calculations), and sets.
- **Lambda Functions:** Custom sorting for timetables, due dates, and transactions.
- **File Handling:**
  - `JSON` (`json.load` / `json.dump`): Main persistence engine.
  - `CSV` (`csv.writer`): Report exports.
  - `Text` (`open(..., 'a')`, `readlines()`): Activity logging.
  - `Binary` (`rb` / `wb`): Archive backup and restoration.
- **Exception & Error Handling:** Comprehensive `try...except` blocks protecting user input and file I/O.

---

## 💻 How to Run

### Option 1: Modern Web UI / UX (Streamlit)
Launch the interactive web dashboard with real-time analytics, visual cards, and charts:
```bash
python -m streamlit run app.py
```

### Option 2: Native Desktop GUI (CustomTkinter)
Launch the dark/light desktop application window:
```bash
python gui.py
```

### Option 3: Google Colab / Jupyter Notebook (.ipynb)
Open the standalone interactive notebook on Google Colab or VS Code:
- Notebook file: `LifeSync_CAP460.ipynb`
- Contains self-contained interactive CLI execution inside Colab cells.

### Option 3: Command-Line Menu-Driven Application
Run the console-based terminal interface:
```bash
python main.py
```

### Option 3: Automated Unit Tests
Verify all core components, OOP models, and file operations:
```bash
python test_lifesync.py
```
