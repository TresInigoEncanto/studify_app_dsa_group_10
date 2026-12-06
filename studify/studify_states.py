import asyncio
from typing import ClassVar
import reflex as rx

from studify.studify_models import (
    Achievement,
    FlashcardItem,
    MaterialItem,
    ProfileStats,
    QuizItem,
    UserProfile,
)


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


class ProfileState(rx.State):
    """Manages student profile details, edit drafts, stats, achievements, and security."""

    YEAR_LEVEL_OPTIONS: ClassVar[list[str]] = [
        "1st Year",
        "2nd Year",
        "3rd Year",
        "4th Year",
    ]

    profile: UserProfile = UserProfile(
        stats=ProfileStats(),
        achievements=[
            Achievement(
                id="streak_7",
                title="7-Day Streak",
                description="Studied 7 days in a row.",
                icon="flame",
                unlocked=True,
            ),
            Achievement(
                id="first_pomodoro",
                title="Focus Starter",
                description="Completed your first Pomodoro session.",
                icon="timer",
                unlocked=True,
            ),
            Achievement(
                id="task_master",
                title="Task Finisher",
                description="Completed 50+ tasks.",
                icon="check-circle",
                unlocked=True,
            ),
            Achievement(
                id="quiz_ace",
                title="Quiz Challenger",
                description="Completed 10+ quizzes.",
                icon="award",
                unlocked=True,
            ),
            Achievement(
                id="study_50h",
                title="50 Hours Club",
                description="Log 50 total study hours.",
                icon="clock",
                unlocked=False,
            ),
            Achievement(
                id="group_collab",
                title="Team Player",
                description="Join a Study Group session.",
                icon="users",
                unlocked=False,
            ),
            Achievement(
                id="night_owl",
                title="Night Owl",
                description="Complete a session past midnight.",
                icon="moon",
                unlocked=False,
            ),
        ],
    )

    is_editing_profile: bool = False
    draft_full_name: str = "Matthew Amos Negrido"
    draft_student_number: str = "2025-00000-MN-0"
    draft_school_email: str = "you@school.edu"
    draft_school: str = "Polytechnic University of the Philippines"
    draft_program: str = "BSCpE"
    draft_year_level: str = "2nd Year"

    show_password_modal: bool = False
    current_password_input: str = ""
    new_password_input: str = ""
    confirm_password_input: str = ""
    status_message: str = ""

    @rx.var
    def xp_percentage(self) -> int:
        if self.profile.max_xp <= 0:
            return 0
        return min(100, int((self.profile.current_xp / self.profile.max_xp) * 100))

    @rx.var
    def profile_subtitle(self) -> str:
        return f"{self.profile.program} · {self.profile.year_level} · {self.profile.school}"

    @rx.var
    def level_badge_text(self) -> str:
        return f"Lv {self.profile.level} · {self.profile.current_xp}/{self.profile.max_xp}"

    @rx.var
    def level_progress_caption(self) -> str:
        return f"Level {self.profile.level} · {self.profile.current_xp} / {self.profile.max_xp} XP"

    @rx.var
    def initials(self) -> str:
        parts = [part[0].upper() for part in self.profile.full_name.split() if part]
        return "".join(parts[:2]) if parts else "ST"

    def set_draft_full_name(self, val: str):
        self.draft_full_name = val

    def set_draft_student_number(self, val: str):
        self.draft_student_number = val

    def set_draft_school_email(self, val: str):
        self.draft_school_email = val

    def set_draft_school(self, val: str):
        self.draft_school = val

    def set_draft_program(self, val: str):
        self.draft_program = val

    def set_draft_year_level(self, val: str):
        self.draft_year_level = val

    def start_editing_profile(self):
        self.draft_full_name = self.profile.full_name
        self.draft_student_number = self.profile.student_number
        self.draft_school_email = self.profile.school_email
        self.draft_school = self.profile.school
        self.draft_program = self.profile.program
        self.draft_year_level = self.profile.year_level
        self.is_editing_profile = True
        self.status_message = ""

    def save_profile_changes(self):
        if not self.draft_full_name.strip():
            self.status_message = "Full name cannot be empty."
            return

        self.profile = UserProfile(
            full_name=self.draft_full_name.strip(),
            student_number=self.draft_student_number.strip(),
            school_email=self.draft_school_email.strip(),
            school=self.draft_school.strip(),
            program=self.draft_program.strip(),
            year_level=self.draft_year_level,
            semester_label=self.profile.semester_label,
            avatar_url=self.profile.avatar_url,
            level=self.profile.level,
            current_xp=self.profile.current_xp,
            max_xp=self.profile.max_xp,
            stats=self.profile.stats,
            achievements=self.profile.achievements,
        )
        self.is_editing_profile = False
        self.status_message = "Profile changes saved."

    def cancel_profile_changes(self):
        self.draft_full_name = self.profile.full_name
        self.draft_student_number = self.profile.student_number
        self.draft_school_email = self.profile.school_email
        self.draft_school = self.profile.school
        self.draft_program = self.profile.program
        self.draft_year_level = self.profile.year_level
        self.is_editing_profile = False
        self.status_message = ""

    def set_show_password_modal(self, is_open: bool):
        self.show_password_modal = is_open
        self.current_password_input = ""
        self.new_password_input = ""
        self.confirm_password_input = ""

    def set_current_password_input(self, val: str):
        self.current_password_input = val

    def set_new_password_input(self, val: str):
        self.new_password_input = val

    def set_confirm_password_input(self, val: str):
        self.confirm_password_input = val

    def submit_password_change(self):
        if len(self.new_password_input) < 6:
            self.status_message = "New password must be at least 6 characters."
            return
        if self.new_password_input != self.confirm_password_input:
            self.status_message = "New passwords do not match."
            return
        self.show_password_modal = False
        self.status_message = "Password updated."

    def logout_user(self):
        return rx.toast.info("Logged out of Studify.")


class AppState(rx.State):
    """Top-level navigation state for the Studify workspace."""

    TABS: ClassVar[list[str]] = ["Home", "Records", "Bag", "Study Group", "Sessions"]
    active_tab: str = "Home"

    def set_tab(self, tab_name: str):
        self.active_tab = tab_name

    def open_profile(self):
        self.active_tab = "Profile"