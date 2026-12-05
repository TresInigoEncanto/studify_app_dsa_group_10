import reflex as rx

TIMER_DURATIONS = {
    "Pomodoro": 25 * 60,
    "Short Break": 5 * 60,
    "Long Break": 15 * 60,
}


class StudifyState(rx.State):
    active_tab: str = "Home"
    timer_mode: str = "Pomodoro"
    seconds_left: int = 25 * 60
    is_running: bool = False

    @rx.var
    def formatted_time(self) -> str:
        mins, secs = divmod(max(self.seconds_left, 0), 60)
        return f"{mins:02d}:{secs:02d}"

    def set_tab(self, tab_name: str):
        self.active_tab = tab_name

    def select_mode(self, mode_name: str):
        self.is_running = False
        self.timer_mode = mode_name
        self.seconds_left = TIMER_DURATIONS.get(mode_name, 25 * 60)

    def toggle_timer(self):
        self.is_running = not self.is_running

    @rx.event(background=True)
    async def tick_timer(self):
        import asyncio

        while True:
            await asyncio.sleep(1)
            async with self:
                if self.is_running and self.seconds_left > 0:
                    self.seconds_left -= 1
                elif self.is_running and self.seconds_left == 0:
                    self.is_running = False


def sidebar_timer() -> rx.Component:
    return rx.vstack(
        rx.hstack(
            *[
                rx.button(
                    mode,
                    on_click=lambda m=mode: StudifyState.select_mode(m),
                    variant="solid" if StudifyState.timer_mode == mode else "soft",
                    size="1",
                )
                for mode in TIMER_DURATIONS
            ],
            spacing="2",
        ),
        rx.text(
            StudifyState.formatted_time,
            font_family="'Press Start 2P', monospace",
            font_size="28px",
        ),
        rx.button(
            rx.cond(StudifyState.is_running, "PAUSE", "START"),
            on_click=StudifyState.toggle_timer,
            width="100%",
        ),
        padding="16px",
        border_radius="12px",
        background="#FFFFFF",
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
                    on_click=lambda t=tab: StudifyState.set_tab(t),
                    variant="solid" if StudifyState.active_tab == tab else "soft",
                    width="100%",
                    justify_content="start",
                )
                for tab in tabs
            ],
            sidebar_timer(),
            width="260px",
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


def index() -> rx.Component:
    return app_shell(
        rx.vstack(
            rx.heading(StudifyState.active_tab, size="7"),
            rx.text(
                "Core shell & timer ready. Next up: Bag (Materials, Cards, Quizzes)."
            ),
            align_items="start",
        )
    )


app = rx.App(
    style={"font_family": "'Inter', sans-serif"},
    stylesheets=[
        "https://fonts.googleapis.com/css2?family=Alfa+Slab+One&family=Inter:wght@400;600;700&family=Press+Start+2P&display=swap"
    ],
)
app.add_page(index, on_load=StudifyState.tick_timer)