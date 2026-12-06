import reflex as rx

from studify.studify_states import AppState, TimerState


class SidebarTimer:
    """Reusable Pomodoro timer widget for the sidebar."""

    @staticmethod
    def render() -> rx.Component:
        return rx.vstack(
            rx.hstack(
                *[
                    rx.button(
                        mode,
                        on_click=TimerState.select_mode(mode),
                        variant=rx.cond(TimerState.timer_mode == mode, "solid", "soft"),
                        size="1",
                    )
                    for mode in TimerState.DURATIONS
                ],
                spacing="2",
                wrap="wrap",
            ),
            rx.text(
                TimerState.formatted_time,
                font_family="'Press Start 2P', monospace",
                font_size="24px",
            ),
            rx.button(
                rx.cond(TimerState.is_running, "PAUSE", "START"),
                on_click=TimerState.toggle_timer,
                width="100%",
            ),
            padding="16px",
            border_radius="12px",
            background="#F8F9FA",
            width="100%",
            spacing="3",
        )


class AppShell:
    """Main application layout with left navigation rail and main content area."""

    @staticmethod
    def render(content: rx.Component) -> rx.Component:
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
                        on_click=AppState.set_tab(tab),
                        variant=rx.cond(AppState.active_tab == tab, "solid", "soft"),
                        width="100%",
                        justify_content="start",
                    )
                    for tab in AppState.TABS
                ],
                rx.spacer(),
                SidebarTimer.render(),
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