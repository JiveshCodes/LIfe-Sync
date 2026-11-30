"""
Data model classes for LifeSync.
Demonstrates Object-Oriented Programming (OOP), encapsulation, properties, and dictionary serialization.
"""

from datetime import datetime


class ScheduleItem:
    """Represents a class timetable entry."""

    DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

    def __init__(self, item_id: int, day: str, subject: str, start_time: str, end_time: str, room: str = "", instructor: str = ""):
        self.item_id = item_id
        self.day = day.capitalize()
        self.subject = subject.strip()
        self.start_time = start_time.strip()
        self.end_time = end_time.strip()
        self.room = room.strip()
        self.instructor = instructor.strip()

    def to_dict(self) -> dict:
        return {
            "id": self.item_id,
            "day": self.day,
            "subject": self.subject,
            "start_time": self.start_time,
            "end_time": self.end_time,
            "room": self.room,
            "instructor": self.instructor,
        }

    @classmethod
    def from_dict(cls, data: dict):
        return cls(
            item_id=data.get("id", 0),
            day=data.get("day", "Monday"),
            subject=data.get("subject", ""),
            start_time=data.get("start_time", ""),
            end_time=data.get("end_time", ""),
            room=data.get("room", ""),
            instructor=data.get("instructor", ""),
        )


class AssignmentItem:
    """Represents a study assignment or project deadline."""

    def __init__(self, item_id: int, subject: str, title: str, due_date: str, status: str = "Pending", notes: str = ""):
        self.item_id = item_id
        self.subject = subject.strip()
        self.title = title.strip()
        self.due_date = due_date.strip()
        self.status = status.capitalize()  # "Pending", "In Progress", "Completed"
        self.notes = notes.strip()

    def to_dict(self) -> dict:
        return {
            "id": self.item_id,
            "subject": self.subject,
            "title": self.title,
            "due_date": self.due_date,
            "status": self.status,
            "notes": self.notes,
        }

    @classmethod
    def from_dict(cls, data: dict):
        return cls(
            item_id=data.get("id", 0),
            subject=data.get("subject", ""),
            title=data.get("title", ""),
            due_date=data.get("due_date", ""),
            status=data.get("status", "Pending"),
            notes=data.get("notes", ""),
        )


class ExamItem:
    """Represents an examination schedule entry."""

    def __init__(self, item_id: int, subject: str, exam_date: str, exam_time: str, venue: str = "", syllabus: str = ""):
        self.item_id = item_id
        self.subject = subject.strip()
        self.exam_date = exam_date.strip()
        self.exam_time = exam_time.strip()
        self.venue = venue.strip()
        self.syllabus = syllabus.strip()

    def to_dict(self) -> dict:
        return {
            "id": self.item_id,
            "subject": self.subject,
            "exam_date": self.exam_date,
            "exam_time": self.exam_time,
            "venue": self.venue,
            "syllabus": self.syllabus,
        }

    @classmethod
    def from_dict(cls, data: dict):
        return cls(
            item_id=data.get("id", 0),
            subject=data.get("subject", ""),
            exam_date=data.get("exam_date", ""),
            exam_time=data.get("exam_time", ""),
            venue=data.get("venue", ""),
            syllabus=data.get("syllabus", ""),
        )


class TransactionItem:
    """Represents an income or expense transaction."""

    CATEGORIES = ["Food", "Transport", "Books/Education", "Entertainment", "Bills", "Health", "Shopping", "Others"]

    def __init__(self, item_id: int, t_type: str, category: str, amount: float, date: str = "", note: str = ""):
        self.item_id = item_id
        self.t_type = t_type.capitalize()  # "Income" or "Expense"
        self.category = category.strip()
        self.amount = float(amount)
        self.date = str(date).strip() if date else datetime.today().strftime("%Y-%m-%d")
        self.note = note.strip()

    def to_dict(self) -> dict:
        return {
            "id": self.item_id,
            "type": self.t_type,
            "category": self.category,
            "amount": self.amount,
            "date": self.date,
            "note": self.note,
        }

    @classmethod
    def from_dict(cls, data: dict):
        return cls(
            item_id=data.get("id", 0),
            t_type=data.get("type", "Expense"),
            category=data.get("category", "Others"),
            amount=data.get("amount", 0.0),
            date=data.get("date", datetime.today().strftime("%Y-%m-%d")),
            note=data.get("note", ""),
        )


class TaskItem:
    """Represents a daily to-do task."""

    PRIORITIES = ["Low", "Medium", "High"]

    def __init__(self, item_id: int, title: str, priority: str = "Medium", completed: bool = False, due_date: str = ""):
        self.item_id = item_id
        self.title = title.strip()
        self.priority = priority.capitalize() if priority.capitalize() in self.PRIORITIES else "Medium"
        self.completed = bool(completed)
        self.due_date = due_date.strip()

    def to_dict(self) -> dict:
        return {
            "id": self.item_id,
            "title": self.title,
            "priority": self.priority,
            "completed": self.completed,
            "due_date": self.due_date,
        }

    @classmethod
    def from_dict(cls, data: dict):
        return cls(
            item_id=data.get("id", 0),
            title=data.get("title", ""),
            priority=data.get("priority", "Medium"),
            completed=data.get("completed", False),
            due_date=data.get("due_date", ""),
        )


class ReminderItem:
    """Represents an important date or deadline reminder."""

    def __init__(self, item_id: int, title: str, event_date: str, note: str = ""):
        self.item_id = item_id
        self.title = title.strip()
        self.event_date = event_date.strip()
        self.note = note.strip()

    def to_dict(self) -> dict:
        return {
            "id": self.item_id,
            "title": self.title,
            "event_date": self.event_date,
            "note": self.note,
        }

    @classmethod
    def from_dict(cls, data: dict):
        return cls(
            item_id=data.get("id", 0),
            title=data.get("title", ""),
            event_date=data.get("event_date", ""),
            note=data.get("note", ""),
        )


class GoalItem:
    """Represents a personal target or habit goal."""

    def __init__(self, item_id: int, title: str, target_date: str, progress: int = 0, status: str = "In Progress"):
        self.item_id = item_id
        self.title = title.strip()
        self.target_date = target_date.strip()
        self.progress = max(0, min(100, int(progress)))  # percentage 0 to 100
        self.status = status

    def to_dict(self) -> dict:
        return {
            "id": self.item_id,
            "title": self.title,
            "target_date": self.target_date,
            "progress": self.progress,
            "status": self.status,
        }

    @classmethod
    def from_dict(cls, data: dict):
        return cls(
            item_id=data.get("id", 0),
            title=data.get("title", ""),
            target_date=data.get("target_date", ""),
            progress=data.get("progress", 0),
            status=data.get("status", "In Progress"),
        )


class DiaryEntry:
    """Represents a personal daily journal entry with mood tracking and gratitude."""

    MOODS = {
        "Great": "🌟",
        "Productive": "⚡",
        "Calm / Peaceful": "🌿",
        "Neutral / Okay": "😐",
        "Tired / Low": "🌧️",
        "Stressed / Anxious": "🌪️",
    }

    def __init__(
        self,
        item_id: int,
        entry_date: str,
        title: str,
        content: str,
        mood: str = "Productive",
        gratitude: str = "",
        tags: list = None,
    ):
        self.item_id = item_id
        self.entry_date = entry_date.strip() if entry_date else datetime.today().strftime("%Y-%m-%d")
        self.title = title.strip()
        self.content = content.strip()
        self.mood = mood if mood in self.MOODS else "Productive"
        self.gratitude = gratitude.strip()
        self.tags = [t.strip() for t in (tags or []) if t.strip()]

    @property
    def mood_emoji(self) -> str:
        return self.MOODS.get(self.mood, "📝")

    def to_dict(self) -> dict:
        return {
            "id": self.item_id,
            "entry_date": self.entry_date,
            "title": self.title,
            "content": self.content,
            "mood": self.mood,
            "gratitude": self.gratitude,
            "tags": self.tags,
        }

    @classmethod
    def from_dict(cls, data: dict):
        return cls(
            item_id=data.get("id", 0),
            entry_date=data.get("entry_date", datetime.today().strftime("%Y-%m-%d")),
            title=data.get("title", ""),
            content=data.get("content", ""),
            mood=data.get("mood", "Productive"),
            gratitude=data.get("gratitude", ""),
            tags=data.get("tags", []),
        )


class NoteItem:
    """Represents a quick thought, study snippet, or scratchpad note."""

    CATEGORIES = ["Quick Thought", "Study / Coding", "Book / Idea", "Personal 🔒", "Clipboard / Scratchpad"]

    def __init__(
        self,
        item_id: int,
        title: str,
        content: str,
        category: str = "Quick Thought",
        is_pinned: bool = False,
        updated_at: str = "",
    ):
        self.item_id = item_id
        self.title = title.strip()
        self.content = content.strip()
        self.category = category if category in self.CATEGORIES else "Quick Thought"
        self.is_pinned = bool(is_pinned)
        self.updated_at = updated_at or datetime.now().strftime("%Y-%m-%d %H:%M")

    def to_dict(self) -> dict:
        return {
            "id": self.item_id,
            "title": self.title,
            "content": self.content,
            "category": self.category,
            "is_pinned": self.is_pinned,
            "updated_at": self.updated_at,
        }

    @classmethod
    def from_dict(cls, data: dict):
        return cls(
            item_id=data.get("id", 0),
            title=data.get("title", ""),
            content=data.get("content", ""),
            category=data.get("category", "Quick Thought"),
            is_pinned=data.get("is_pinned", False),
            updated_at=data.get("updated_at", ""),
        )

