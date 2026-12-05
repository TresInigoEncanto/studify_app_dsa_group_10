import asyncio
from dataclasses import dataclass
import reflex as rx

TIMER_DURATIONS = {
    "Pomodoro": 25 * 60,
    "Short Break": 5 * 60,
    "Long Break": 15 * 60,
}

BAG_SUBTABS = ["Materials", "Cards", "Quizzes"]


@dataclass
class MaterialItem:
    title: str
    notes: str


@dataclass
class FlashcardItem:
    front: str
    back: str


@dataclass
class QuizItem:
    question: str
    answer: str


class StudifyState(rx.State):
    active_tab: str = "Home"
    bag_subtab: str = "Materials"

    timer_mode: str = "Pomodoro"
    seconds_left: int = 25 * 60
    is_running: bool = False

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

    @rx.var
    def formatted_time(self) -> str:
        mins, secs = divmod(max(self.seconds_left, 0), 60)
        return f"{mins:02d}:{secs:02d}"

    def set_tab(self, tab_name: str):
        self.active_tab = tab_name

    def set_bag_subtab(self, subtab_name: str):
        self.bag_subtab = subtab_name

    def select_mode(self, mode_name: str):
        self.is_running = False
        self.timer_mode = mode_name
        self.seconds_left = TIMER_DURATIONS.get(mode_name, 25 * 60)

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


def sidebar_timer() -> rx.Component:
    return rx.vstack(
        rx.hstack(
            *[
                rx.button(
                    mode,
                    on_click=StudifyState.select_mode(mode),
                    variant=rx.cond(StudifyState.timer_mode == mode, "solid", "soft"),
                    size="1",
                )
                for mode in TIMER_DURATIONS
            ],
            spacing="2",
            wrap="wrap",
        ),
        rx.text(
            StudifyState.formatted_time,
            font_family="'Press Start 2P', monospace",
            font_size="24px",
        ),
        rx.button(
            rx.cond(StudifyState.is_running, "PAUSE", "START"),
            on_click=StudifyState.toggle_timer,
            width="100%",
        ),
        padding="16px",
        border_radius="12px",
        background="#F8F9FA",
        width="100%",
        spacing="3",
    )


def app_shell(content: rx.Component) -> rx.Component:
    tabs = ["Home", "Records", "Bag", "Study Group", "Sessions"]
    return rx.hstack(
        rx.vstack(
            rx.text(
                "STUDIFY",
                font_family="'Alfa Slab One', sans-serif",
                font_size="28px",
            ),
            *[
                rx.button(
                    tab,
                    on_click=StudifyState.set_tab(tab),
                    variant=rx.cond(StudifyState.active_tab == tab, "solid", "soft"),
                    width="100%",
                    justify_content="start",
                )
                for tab in tabs
            ],
            rx.spacer(),
            sidebar_timer(),
            width="270px",
            min_height="100vh",
            padding="20px",
            background="#FFFFFF",
            spacing="3",
        ),
        rx.box(
            content,
            flex="1",
            min_height="100vh",
            padding="28px",
            background="#F5F5F5",
        ),
        spacing="0",
        width="100%",
    )


def materials_section() -> rx.Component:
    return rx.vstack(
        rx.hstack(
            rx.input(
                placeholder="Material title",
                value=StudifyState.material_title,
                on_change=StudifyState.set_material_title,
                flex="1",
            ),
            rx.input(
                placeholder="Key summary or notes",
                value=StudifyState.material_notes,
                on_change=StudifyState.set_material_notes,
                flex="2",
            ),
            rx.button("Add Material", on_click=StudifyState.add_material),
            width="100%",
            spacing="2",
        ),
        rx.foreach(
            StudifyState.materials,
            lambda item: rx.box(
                rx.vstack(
                    rx.text(item.title, font_weight="700"),
                    rx.text(item.notes, color="#4B5563", size="2"),
                    align_items="start",
                    spacing="1",
                ),
                padding="14px",
                border_radius="10px",
                background="#FFFFFF",
                width="100%",
            ),
        ),
        width="100%",
        spacing="3",
        align_items="start",
    )


def cards_section() -> rx.Component:
    return rx.vstack(
        rx.hstack(
            rx.input(
                placeholder="Flashcard front",
                value=StudifyState.card_front,
                on_change=StudifyState.set_card_front,
                flex="1",
            ),
            rx.input(
                placeholder="Flashcard back",
                value=StudifyState.card_back,
                on_change=StudifyState.set_card_back,
                flex="1",
            ),
            rx.button("Add Card", on_click=StudifyState.add_flashcard),
            width="100%",
            spacing="2",
        ),
        rx.foreach(
            StudifyState.flashcards,
            lambda card: rx.box(
                rx.vstack(
                    rx.hstack(
                        rx.text("Q:", font_weight="700"),
                        rx.text(card.front, font_weight="700"),
                        spacing="1",
                    ),
                    rx.hstack(
                        rx.text("A:", color="#2563EB", size="2"),
                        rx.text(card.back, color="#2563EB", size="2"),
                        spacing="1",
                    ),
                    align_items="start",
                    spacing="1",
                ),
                padding="14px",
                border_radius="10px",
                background="#FFFFFF",
                width="100%",
            ),
        ),
        width="100%",
        spacing="3",
        align_items="start",
    )


def quizzes_section() -> rx.Component:
    return rx.vstack(
        rx.hstack(
            rx.input(
                placeholder="Quiz question",
                value=StudifyState.quiz_question,
                on_change=StudifyState.set_quiz_question,
                flex="2",
            ),
            rx.input(
                placeholder="Expected answer",
                value=StudifyState.quiz_answer,
                on_change=StudifyState.set_quiz_answer,
                flex="1",
            ),
            rx.button("Add Quiz Item", on_click=StudifyState.add_quiz),
            width="100%",
            spacing="2",
        ),
        rx.foreach(
            StudifyState.quizzes,
            lambda q: rx.box(
                rx.vstack(
                    rx.text(q.question, font_weight="700"),
                    rx.hstack(
                        rx.text("Answer:", color="#059669", size="2"),
                        rx.text(q.answer, color="#059669", size="2"),
                        spacing="1",
                    ),
                    align_items="start",
                    spacing="1",
                ),
                padding="14px",
                border_radius="10px",
                background="#FFFFFF",
                width="100%",
            ),
        ),
        width="100%",
        spacing="3",
        align_items="start",
    )


def bag_view() -> rx.Component:
    return rx.vstack(
        rx.heading("Bag", size="7"),
        rx.text("Organize your study materials, flashcards, and quiz items."),
        rx.hstack(
            *[
                rx.button(
                    subtab,
                    on_click=StudifyState.set_bag_subtab(subtab),
                    variant=rx.cond(StudifyState.bag_subtab == subtab, "solid", "outline"),
                )
                for subtab in BAG_SUBTABS
            ],
            spacing="2",
        ),
        rx.cond(
            StudifyState.bag_subtab == "Materials",
            materials_section(),
            rx.cond(
                StudifyState.bag_subtab == "Cards",
                cards_section(),
                quizzes_section(),
            ),
        ),
        width="100%",
        spacing="4",
        align_items="start",
    )


def index() -> rx.Component:
    return app_shell(
        rx.cond(
            StudifyState.active_tab == "Bag",
            bag_view(),
            rx.vstack(
                rx.heading(StudifyState.active_tab, size="7"),
                rx.text("Workspace section ready for next feature pass."),
                align_items="start",
            ),
        )
    )


app = rx.App(
    style={"font_family": "'Inter', sans-serif"},
    stylesheets=[
        "https://fonts.googleapis.com/css2?family=Alfa+Slab+One&family=Inter:wght@400;600;700&family=Press+Start+2P&display=swap"
    ],
)
app.add_page(index, on_load=StudifyState.tick_timer)