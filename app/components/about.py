import reflex as rx
from app.states.state import SchoolState


def stat_card(stat: dict) -> rx.Component:
    return rx.el.div(
        rx.icon(stat["icon"], class_name="h-8 w-8 text-emerald-500"),
        rx.el.p(stat["value"], class_name="text-3xl font-bold text-gray-900 mt-2"),
        rx.el.p(stat["label"], class_name="text-sm text-gray-600 font-medium"),
        class_name="bg-white p-6 rounded-2xl border border-gray-200 shadow-sm flex flex-col items-center text-center",
    )


def about_section() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.el.h2(
                    "چرا هنرستان و دبیرستان امام حسن (ع)؟",
                    class_name="text-3xl font-bold text-gray-900 tracking-tight",
                ),
                rx.el.p(
                    "ما با ارائه ترکیبی از آموزش\u200cهای فنی و حرفه\u200cای در کنار رشته\u200cهای نظری، دانش\u200cآموزان را برای ورود به بازار کار یا ادامه تحصیل در دانشگاه\u200cها آماده می\u200cکنیم.",
                    class_name="mt-4 text-lg text-gray-600 max-w-3xl mx-auto",
                ),
                class_name="text-center",
            ),
            rx.el.div(
                rx.foreach(SchoolState.stats, stat_card),
                class_name="mt-12 grid grid-cols-2 md:grid-cols-4 gap-4 md:gap-8",
            ),
            class_name="container mx-auto px-4 py-24",
        ),
        id="about",
        class_name="bg-white",
    )