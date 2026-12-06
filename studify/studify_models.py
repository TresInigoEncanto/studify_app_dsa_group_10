from abc import ABC, abstractmethod
from dataclasses import dataclass, field


@dataclass
class StudyItem(ABC):
    """Base model for study items stored inside the user's Bag."""

    @abstractmethod
    def summary_line(self) -> str:
        """Return a short single-line summary for compact views."""


@dataclass
class MaterialItem(StudyItem):
    title: str
    notes: str

    def summary_line(self) -> str:
        return f"{self.title}: {self.notes}"


@dataclass
class FlashcardItem(StudyItem):
    front: str
    back: str

    def summary_line(self) -> str:
        return f"Q: {self.front} -> A: {self.back}"


@dataclass
class QuizItem(StudyItem):
    question: str
    answer: str

    def summary_line(self) -> str:
        return f"{self.question} ({self.answer})"


@dataclass
class Achievement:
    """Represents a single unlockable badge in the Achievements grid."""

    id: str
    title: str
    description: str
    icon: str
    unlocked: bool = False


@dataclass
class ProfileStats:
    """Summary study metrics displayed on the Account Profile cards."""

    streak_days: int = 7
    total_study_hours: int = 42
    tasks_completed: int = 58
    quizzes_taken: int = 12


@dataclass
class UserProfile:
    """Core student profile details, XP progression, and achievements."""

    full_name: str = "Matthew Amos Negrido"
    student_number: str = "2025-00000-MN-0"
    school_email: str = "you@school.edu"
    school: str = "Polytechnic University of the Philippines"
    program: str = "BSCpE"
    year_level: str = "2nd Year"
    semester_label: str = "1st Sem 2026-2027"
    avatar_url: str = ""
    level: int = 5
    current_xp: int = 340
    max_xp: int = 500
    stats: ProfileStats = field(default_factory=ProfileStats)
    achievements: list[Achievement] = field(default_factory=list)

    @property
    def xp_percentage(self) -> int:
        if self.max_xp <= 0:
            return 0
        return min(100, int((self.current_xp / self.max_xp) * 100))

    @property
    def profile_subtitle(self) -> str:
        return f"{self.program} · {self.year_level} · {self.school}"

    @property
    def initials(self) -> str:
        parts = [part[0].upper() for part in self.full_name.split() if part]
        return "".join(parts[:2]) if parts else "ST"