import reflex as rx

from studify.components import AppShell, BagView, ProfileView
from studify.studify_states import AppState, TimerState


def _workspace_content() -> rx.Component:
    return rx.cond(
        AppState.active_tab == "Bag",
        BagView.render(),
        rx.cond(
            AppState.active_tab == "Profile",
            ProfileView.render(),
            rx.vstack(
                rx.heading(AppState.active_tab, size="7"),
                rx.text("Workspace section ready for next feature pass."),
                align_items="start",
            ),
        ),
    )


def index() -> rx.Component:
    return AppShell.render(_workspace_content())


app = rx.App(
    style={"font_family": "'Inter', sans-serif"},
    stylesheets=[
        "https://fonts.googleapis.com/css2?family=Alfa+Slab+One&family=Inter:wght@400;600;700&family=Press+Start+2P&display=swap"
    ],
)
app.add_page(index, on_load=TimerState.tick_timer)