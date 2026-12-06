from abc import ABC, abstractmethod
from dataclasses import dataclass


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