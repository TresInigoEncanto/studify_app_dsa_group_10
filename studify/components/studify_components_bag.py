import reflex as rx

from studify.studify_states import BagState


class BagView:
    """Renders the Bag workspace with Materials, Cards, and Quizzes subtabs."""

    @staticmethod
    def materials_section() -> rx.Component:
        return rx.vstack(
            rx.hstack(
                rx.input(
                    placeholder="Material title",
                    value=BagState.material_title,
                    on_change=BagState.set_material_title,
                    flex="1",
                ),
                rx.input(
                    placeholder="Key summary or notes",
                    value=BagState.material_notes,
                    on_change=BagState.set_material_notes,
                    flex="2",
                ),
                rx.button("Add Material", on_click=BagState.add_material),
                width="100%",
                spacing="2",
            ),
            rx.foreach(
                BagState.materials,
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

    @staticmethod
    def cards_section() -> rx.Component:
        return rx.vstack(
            rx.hstack(
                rx.input(
                    placeholder="Flashcard front",
                    value=BagState.card_front,
                    on_change=BagState.set_card_front,
                    flex="1",
                ),
                rx.input(
                    placeholder="Flashcard back",
                    value=BagState.card_back,
                    on_change=BagState.set_card_back,
                    flex="1",
                ),
                rx.button("Add Card", on_click=BagState.add_flashcard),
                width="100%",
                spacing="2",
            ),
            rx.foreach(
                BagState.flashcards,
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

    @staticmethod
    def quizzes_section() -> rx.Component:
        return rx.vstack(
            rx.hstack(
                rx.input(
                    placeholder="Quiz question",
                    value=BagState.quiz_question,
                    on_change=BagState.set_quiz_question,
                    flex="2",
                ),
                rx.input(
                    placeholder="Expected answer",
                    value=BagState.quiz_answer,
                    on_change=BagState.set_quiz_answer,
                    flex="1",
                ),
                rx.button("Add Quiz Item", on_click=BagState.add_quiz),
                width="100%",
                spacing="2",
            ),
            rx.foreach(
                BagState.quizzes,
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

    @classmethod
    def render(cls) -> rx.Component:
        return rx.vstack(
            rx.heading("Bag", size="7"),
            rx.text("Organize your study materials, flashcards, and quiz items."),
            rx.hstack(
                *[
                    rx.button(
                        subtab,
                        on_click=BagState.set_bag_subtab(subtab),
                        variant=rx.cond(BagState.bag_subtab == subtab, "solid", "outline"),
                    )
                    for subtab in BagState.SUBTABS
                ],
                spacing="2",
            ),
            rx.cond(
                BagState.bag_subtab == "Materials",
                cls.materials_section(),
                rx.cond(
                    BagState.bag_subtab == "Cards",
                    cls.cards_section(),
                    cls.quizzes_section(),
                ),
            ),
            width="100%",
            spacing="4",
            align_items="start",
        )