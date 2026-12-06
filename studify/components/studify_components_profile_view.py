import reflex as rx

from studify.studify_models import Achievement
from studify.studify_states import ProfileState


class ProfileView:
    """Account Profile view focused on layout hierarchy and ProfileState bindings."""

    @staticmethod
    def _header() -> rx.Component:
        return rx.hstack(
            rx.vstack(
                rx.text(ProfileState.profile.semester_label, size="2"),
                rx.heading("Account Profile", size="7"),
                rx.text("Your details, progress, and achievements.", size="2"),
                spacing="1",
                align_items="start",
            ),
            rx.spacer(),
            rx.hstack(
                rx.icon(tag="bell", size=18),
                rx.text(ProfileState.level_badge_text, size="2", weight="bold"),
                spacing="3",
                align="center",
            ),
            width="100%",
            align="center",
        )

    @staticmethod
    def _hero_card() -> rx.Component:
        return rx.vstack(
            rx.hstack(
                rx.center(
                    rx.text(ProfileState.initials, weight="bold", size="5"),
                    width="64px",
                    height="64px",
                    border_radius="999px",
                    border="1px solid",
                ),
                rx.vstack(
                    rx.heading(ProfileState.profile.full_name, size="6"),
                    rx.text(ProfileState.profile_subtitle, size="2"),
                    spacing="1",
                    align_items="start",
                ),
                rx.spacer(),
                rx.button(
                    "Edit Profile",
                    on_click=ProfileState.start_editing_profile,
                ),
                width="100%",
                align="center",
                spacing="4",
            ),
            rx.vstack(
                rx.progress(value=ProfileState.xp_percentage, width="100%"),
                rx.text(ProfileState.level_progress_caption, size="2"),
                width="100%",
                spacing="1",
                align_items="start",
            ),
            width="100%",
            padding="20px",
            border="1px solid",
            border_radius="12px",
            spacing="4",
        )

    @staticmethod
    def _stat_card(label: str, value: rx.Var) -> rx.Component:
        return rx.vstack(
            rx.text(value, size="6", weight="bold"),
            rx.text(label, size="2"),
            padding="16px",
            border="1px solid",
            border_radius="12px",
            spacing="1",
            align_items="start",
            width="100%",
        )

    @staticmethod
    def _stats_row() -> rx.Component:
        return rx.hstack(
            ProfileView._stat_card("Current streak", ProfileState.profile.stats.streak_days),
            ProfileView._stat_card("Total study time", ProfileState.profile.stats.total_study_hours),
            ProfileView._stat_card("Tasks completed", ProfileState.profile.stats.tasks_completed),
            ProfileView._stat_card("Quizzes taken", ProfileState.profile.stats.quizzes_taken),
            width="100%",
            spacing="4",
        )

    @staticmethod
    def _personal_info_card() -> rx.Component:
        is_disabled = ~ProfileState.is_editing_profile
        return rx.vstack(
            rx.heading("Personal information", size="4"),
            rx.hstack(
                rx.vstack(
                    rx.text("Full Name", size="2"),
                    rx.input(
                        value=ProfileState.draft_full_name,
                        on_change=ProfileState.set_draft_full_name,
                        disabled=is_disabled,
                        width="100%",
                    ),
                    width="100%",
                    spacing="1",
                    align_items="start",
                ),
                rx.vstack(
                    rx.text("Student number", size="2"),
                    rx.input(
                        value=ProfileState.draft_student_number,
                        on_change=ProfileState.set_draft_student_number,
                        disabled=is_disabled,
                        width="100%",
                    ),
                    width="100%",
                    spacing="1",
                    align_items="start",
                ),
                width="100%",
                spacing="4",
            ),
            rx.vstack(
                rx.text("School email", size="2"),
                rx.input(
                    value=ProfileState.draft_school_email,
                    on_change=ProfileState.set_draft_school_email,
                    disabled=is_disabled,
                    width="100%",
                ),
                width="100%",
                spacing="1",
                align_items="start",
            ),
            rx.vstack(
                rx.text("School", size="2"),
                rx.input(
                    value=ProfileState.draft_school,
                    on_change=ProfileState.set_draft_school,
                    disabled=is_disabled,
                    width="100%",
                ),
                width="100%",
                spacing="1",
                align_items="start",
            ),
            rx.hstack(
                rx.vstack(
                    rx.text("Program", size="2"),
                    rx.input(
                        value=ProfileState.draft_program,
                        on_change=ProfileState.set_draft_program,
                        disabled=is_disabled,
                        width="100%",
                    ),
                    width="100%",
                    spacing="1",
                    align_items="start",
                ),
                rx.vstack(
                    rx.text("Year level", size="2"),
                    rx.select(
                        ProfileState.YEAR_LEVEL_OPTIONS,
                        value=ProfileState.draft_year_level,
                        on_change=ProfileState.set_draft_year_level,
                        disabled=is_disabled,
                        width="100%",
                    ),
                    width="100%",
                    spacing="1",
                    align_items="start",
                ),
                width="100%",
                spacing="4",
            ),
            rx.cond(
                ProfileState.status_message != "",
                rx.text(ProfileState.status_message, size="2"),
            ),
            rx.hstack(
                rx.button(
                    "Save Changes",
                    on_click=ProfileState.save_profile_changes,
                    disabled=is_disabled,
                ),
                rx.button(
                    "Cancel",
                    on_click=ProfileState.cancel_profile_changes,
                    disabled=is_disabled,
                ),
                spacing="3",
            ),
            width="100%",
            padding="20px",
            border="1px solid",
            border_radius="12px",
            spacing="4",
            align_items="start",
        )

    @staticmethod
    def _achievement_badge(item: Achievement) -> rx.Component:
        return rx.center(
            rx.text(
                rx.cond(item.unlocked, item.title[:2].upper(), "?"),
                size="2",
                weight="bold",
            ),
            title=item.title,
            width="44px",
            height="44px",
            border_radius="999px",
            border="1px solid",
        )

    @staticmethod
    def _achievements_card() -> rx.Component:
        return rx.vstack(
            rx.heading("Achievements", size="4"),
            rx.hstack(
                rx.foreach(
                    ProfileState.profile.achievements,
                    ProfileView._achievement_badge,
                ),
                wrap="wrap",
                spacing="3",
            ),
            width="100%",
            padding="20px",
            border="1px solid",
            border_radius="12px",
            spacing="3",
            align_items="start",
        )

    @staticmethod
    def _password_modal() -> rx.Component:
        return rx.dialog.root(
            rx.dialog.content(
                rx.dialog.title("Change Password"),
                rx.vstack(
                    rx.input(
                        placeholder="Current password",
                        type="password",
                        value=ProfileState.current_password_input,
                        on_change=ProfileState.set_current_password_input,
                        width="100%",
                    ),
                    rx.input(
                        placeholder="New password",
                        type="password",
                        value=ProfileState.new_password_input,
                        on_change=ProfileState.set_new_password_input,
                        width="100%",
                    ),
                    rx.input(
                        placeholder="Confirm new password",
                        type="password",
                        value=ProfileState.confirm_password_input,
                        on_change=ProfileState.set_confirm_password_input,
                        width="100%",
                    ),
                    rx.hstack(
                        rx.button(
                            "Update Password",
                            on_click=ProfileState.submit_password_change,
                        ),
                        rx.button(
                            "Close",
                            on_click=ProfileState.set_show_password_modal(False),
                        ),
                        spacing="3",
                    ),
                    spacing="3",
                    width="100%",
                ),
            ),
            open=ProfileState.show_password_modal,
            on_open_change=ProfileState.set_show_password_modal,
        )

    @staticmethod
    def _security_card() -> rx.Component:
        return rx.vstack(
            rx.heading("Security", size="4"),
            rx.button(
                "Change Password",
                on_click=ProfileState.set_show_password_modal(True),
                width="100%",
            ),
            rx.button(
                "Log Out",
                on_click=ProfileState.logout_user,
                width="100%",
            ),
            ProfileView._password_modal(),
            width="100%",
            padding="20px",
            border="1px solid",
            border_radius="12px",
            spacing="3",
            align_items="start",
        )

    @staticmethod
    def render() -> rx.Component:
        return rx.vstack(
            ProfileView._header(),
            ProfileView._hero_card(),
            ProfileView._stats_row(),
            rx.hstack(
                rx.box(ProfileView._personal_info_card(), flex="3"),
                rx.vstack(
                    ProfileView._achievements_card(),
                    ProfileView._security_card(),
                    flex="2",
                    spacing="4",
                    width="100%",
                ),
                width="100%",
                spacing="4",
                align_items="start",
            ),
            width="100%",
            spacing="4",
        )