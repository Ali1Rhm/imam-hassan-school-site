import reflex as rx
from app.states.state import SchoolState


def staff_card(staff: dict, is_manager: bool = False) -> rx.Component:
    return rx.el.div(
        rx.image(
            src=staff["image_url"],
            alt=staff["name"],
            class_name=rx.cond(
                is_manager,
                "w-24 h-24 rounded-full object-cover mx-auto border-4 border-white shadow-lg",
                "w-20 h-20 rounded-full object-cover mx-auto",
            ),
        ),
        rx.el.h3(
            staff["name"],
            class_name=rx.cond(
                is_manager,
                "mt-4 font-bold text-lg text-gray-800",
                "mt-3 font-semibold text-base text-gray-700",
            ),
        ),
        rx.el.p(
            staff["role"],
            class_name=rx.cond(
                is_manager,
                "text-sm text-emerald-600 font-semibold",
                "text-xs text-gray-500 font-medium",
            ),
        ),
        class_name="bg-white p-4 rounded-xl border border-gray-200 text-center shadow-sm",
    )


def organization_section() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.el.h2(
                    "کادر آموزشی و اداری",
                    class_name="text-3xl font-bold text-gray-900 tracking-tight",
                ),
                rx.el.p(
                    "با تیم متخصص و متعهد هنرستان و دبیرستان امام حسن (ع) آشنا شوید.",
                    class_name="mt-4 text-lg text-gray-600 max-w-3xl mx-auto",
                ),
                class_name="text-center mb-12",
            ),
            rx.el.div(
                staff_card(SchoolState.management_staff[0], is_manager=True),
                class_name="flex justify-center mb-8",
            ),
            rx.el.div(
                rx.foreach(
                    SchoolState.management_staff[1:],
                    lambda s: staff_card(s, is_manager=True),
                ),
                class_name="grid grid-cols-1 md:grid-cols-3 gap-8 mb-16",
            ),
            rx.el.div(
                rx.el.h3("کادر اساتید", class_name="text-2xl font-bold text-gray-800"),
                class_name="text-center mb-12",
            ),
            rx.el.div(
                rx.foreach(SchoolState.teachers, staff_card),
                class_name="grid grid-cols-2 sm:grid-cols-3 md:grid-cols-4 lg:grid-cols-5 xl:grid-cols-6 gap-6",
            ),
            class_name="container mx-auto px-4 py-24",
        ),
        id="organization",
        class_name="bg-gray-50",
    )