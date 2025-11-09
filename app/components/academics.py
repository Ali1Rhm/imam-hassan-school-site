import reflex as rx
from app.states.state import SchoolState


def program_card(program: dict) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.icon(program["icon"], class_name="h-8 w-8 text-white"),
            class_name="bg-emerald-600 p-4 rounded-lg w-fit",
        ),
        rx.el.h3(program["name"], class_name="mt-4 font-bold text-lg text-gray-900"),
        rx.el.p(program["description"], class_name="mt-1 text-sm text-gray-600"),
        class_name="bg-white p-6 rounded-xl border border-gray-200 shadow-sm",
    )


def academics_section() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.el.h2(
                    "رشته\u200cهای تحصیلی",
                    class_name="text-3xl font-bold text-gray-900 tracking-tight",
                ),
                rx.el.p(
                    "با رشته\u200cهای متنوع ما، مسیر آینده شغلی یا تحصیلی خود را بسازید.",
                    class_name="mt-4 text-lg text-gray-600 max-w-3xl mx-auto",
                ),
                class_name="text-center",
            ),
            rx.el.div(
                rx.foreach(SchoolState.programs, program_card),
                class_name="mt-12 grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8 justify-center",
            ),
            class_name="container mx-auto px-4 py-24",
        ),
        id="academics",
        class_name="bg-white",
    )