import asyncio
from typing import ClassVar
import reflex as rx

from studify.studify_models import FlashcardItem, MaterialItem, QuizItem


class TimerState(rx.State):
    """Manages Pomodoro and break countdown state."""

    DURATIONS: ClassVar[dict[str, int]] = {
        "Pomodoro": 25 * 60,
        "Short Break": 5 * 60,
        "Long Break": 15 * 60,
    }

    timer_mode: str = "Pomodoro"
    seconds_left: int = 25 * 60
    is_running: bool = False

    @rx.var
    def formatted_time(self) -> str:
        mins, secs = divmod(max(self.seconds_left, 0), 60)
        return f"{mins:02d}:{secs:02d}"

    def select_mode(self, mode_name: str):
        self.is_running = False
        self.timer_mode = mode_name
        self.seconds_left = self.DURATIONS.get(mode_name, 25 * 60)

    def toggle_timer(self):
        self.is_running = not self.is_running

    @rx.event(background=True)
    async def tick_timer(self):
        while True:
            await asyncio.sleep(1)
            async with self:
                if self.is_running and self.seconds_left > 0:
                    self.seconds_left -= 1
                elif self.is_running and self.seconds_left == 0:
                    self.is_running = False


class BagState(rx.State):
    """Manages study materials, flashcards, and quiz items."""

    SUBTABS: ClassVar[list[str]] = ["Materials", "Cards", "Quizzes"]

    bag_subtab: str = "Materials"

    material_title: str = ""
    material_notes: str = ""
    materials: list[MaterialItem] = [
        MaterialItem(
            title="Data Structures — Trees & Graphs",
            notes="BFS/DFS traversal, adjacency list vs. matrix, priority queues.",
        )
    ]

    card_front: str = ""
    card_back: str = ""
    flashcards: list[FlashcardItem] = [
        FlashcardItem(
            front="Binary search time complexity?",
            back="O(log n)",
        )
    ]

    quiz_question: str = ""
    quiz_answer: str = ""
    quizzes: list[QuizItem] = [
        QuizItem(
            question="Which structure uses FIFO?",
            answer="Queue",
        )
    ]

    def set_bag_subtab(self, subtab_name: str):
        self.bag_subtab = subtab_name

    def set_material_title(self, val: str):
        self.material_title = val

    def set_material_notes(self, val: str):
        self.material_notes = val

    def add_material(self):
        title = self.material_title.strip()
        notes = self.material_notes.strip()
        if title:
            self.materials.append(
                MaterialItem(
                    title=title,
                    notes=notes if notes else "No notes added yet.",
                )
            )
            self.material_title = ""
            self.material_notes = ""

    def set_card_front(self, val: str):
        self.card_front = val

    def set_card_back(self, val: str):
        self.card_back = val

    def add_flashcard(self):
        front = self.card_front.strip()
        back = self.card_back.strip()
        if front and back:
            self.flashcards.append(FlashcardItem(front=front, back=back))
            self.card_front = ""
            self.card_back = ""

    def set_quiz_question(self, val: str):
        self.quiz_question = val

    def set_quiz_answer(self, val: str):
        self.quiz_answer = val

    def add_quiz(self):
        question = self.quiz_question.strip()
        answer = self.quiz_answer.strip()
        if question and answer:
            self.quizzes.append(QuizItem(question=question, answer=answer))
            self.quiz_question = ""
            self.quiz_answer = ""


class AppState(rx.State):
    """Top-level navigation state for the Studify workspace."""

    TABS: ClassVar[list[str]] = ["Home", "Records", "Bag", "Study Group", "Sessions"]
    active_tab: str = "Home"

    def set_tab(self, tab_name: str):
        self.active_tab = tab_name