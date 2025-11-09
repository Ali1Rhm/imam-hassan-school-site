import reflex as rx
from app.states.state import SchoolState


def news_card(article: dict) -> rx.Component:
    return rx.el.a(
        rx.el.div(
            rx.image(
                src=article["image_url"],
                alt=article["title"],
                class_name="w-full h-48 object-cover rounded-t-xl",
            ),
            rx.el.div(
                rx.el.span(
                    article["category"],
                    class_name="text-xs font-semibold text-emerald-700 bg-emerald-100 px-2 py-1 rounded-full w-fit",
                ),
                rx.el.h3(
                    article["title"],
                    class_name="mt-3 font-bold text-lg text-gray-900 line-clamp-2",
                ),
                rx.el.p(
                    article["excerpt"],
                    class_name="mt-2 text-sm text-gray-600 line-clamp-3",
                ),
                class_name="p-6 flex-grow",
            ),
            rx.el.div(
                rx.el.p(article["date"], class_name="text-xs text-gray-500"),
                rx.el.div(
                    "ادامه مطلب",
                    rx.icon("arrow-left", class_name="mr-1 h-4 w-4"),
                    class_name="flex items-center text-sm font-semibold text-emerald-600",
                ),
                class_name="p-6 pt-0 flex justify-between items-center",
            ),
            class_name="bg-white rounded-xl border border-gray-200 shadow-sm overflow-hidden h-full flex flex-col",
        ),
        href=f"/news/{article['id']}",
        class_name="block hover:shadow-lg transition-shadow duration-300 rounded-xl transform hover:-translate-y-1",
    )


def news_section() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.el.h2(
                    "آخرین اخبار و رویدادها",
                    class_name="text-3xl font-bold text-gray-900 tracking-tight",
                ),
                rx.el.p(
                    "از آخرین دستاوردها و اتفاقات هنرستان و دبیرستان امام حسن (ع) باخبر شوید.",
                    class_name="mt-4 text-lg text-gray-600",
                ),
                class_name="text-center",
            ),
            rx.el.div(
                rx.foreach(SchoolState.news, news_card),
                class_name="mt-12 grid md:grid-cols-2 lg:grid-cols-3 gap-8",
            ),
            class_name="container mx-auto px-4 py-24",
        ),
        id="news",
        class_name="bg-gray-50",
    )