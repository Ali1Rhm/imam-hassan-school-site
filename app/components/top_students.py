import reflex as rx
from app.states.state import SchoolState


def student_card(student: dict) -> rx.Component:
    return rx.el.div(
        rx.image(
            src=student["image_url"],
            alt=student["name"],
            class_name="w-32 h-32 rounded-full object-cover mx-auto border-4 border-white shadow-md",
        ),
        rx.el.h3(student["name"], class_name="mt-4 font-bold text-lg text-gray-800"),
        rx.el.p(
            student["grade_label"], class_name="text-sm text-emerald-600 font-semibold"
        ),
        class_name="bg-gray-50 p-6 rounded-2xl border border-gray-200 text-center transform transition-transform duration-300 hover:scale-105 hover:shadow-lg",
    )


def top_students_section() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.el.h2(
                    "دانش آموزان برتر ماه",
                    class_name="text-3xl font-bold text-gray-900 tracking-tight",
                ),
                rx.el.p(
                    "آشنایی با نوابغ و آینده سازان هنرستان و دبیرستان امام حسن (ع)",
                    class_name="mt-4 text-lg text-gray-600 max-w-3xl mx-auto",
                ),
                class_name="text-center",
            ),
            rx.el.div(
                rx.foreach(SchoolState.top_students, student_card),
                class_name="mt-12 grid grid-cols-1 md:grid-cols-3 gap-8",
            ),
            class_name="container mx-auto px-4 py-24",
        ),
        class_name="bg-white",
    )