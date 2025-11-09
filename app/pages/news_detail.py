import reflex as rx
from app.states.state import SchoolState
from app.components.navbar import navbar
from app.components.footer import footer


def news_detail_page() -> rx.Component:
    return rx.el.div(
        navbar(),
        rx.el.main(
            rx.cond(
                SchoolState.selected_article,
                rx.el.div(
                    rx.el.div(
                        rx.el.a(
                            rx.icon("arrow-right", class_name="ml-2 h-4 w-4"),
                            "بازگشت به اخبار",
                            href="/#news",
                            class_name="inline-flex items-center text-sm font-medium text-emerald-600 hover:text-emerald-800 mb-8",
                        ),
                        rx.el.span(
                            SchoolState.selected_article["category"],
                            class_name="text-sm font-semibold text-emerald-700 bg-emerald-100 px-3 py-1 rounded-full w-fit",
                        ),
                        rx.el.h1(
                            SchoolState.selected_article["title"],
                            class_name="mt-4 text-4xl font-bold text-gray-900 tracking-tight",
                        ),
                        rx.el.p(
                            SchoolState.selected_article["date"],
                            class_name="mt-4 text-sm text-gray-500",
                        ),
                        rx.image(
                            src=SchoolState.selected_article["image_url"],
                            alt=SchoolState.selected_article["title"],
                            class_name="mt-8 w-full h-auto max-h-[500px] object-cover rounded-2xl shadow-lg",
                        ),
                        rx.el.div(
                            rx.el.p(
                                SchoolState.selected_article["content"],
                                class_name="text-lg leading-relaxed text-gray-700",
                            ),
                            class_name="mt-12 prose prose-lg max-w-none",
                        ),
                        class_name="max-w-4xl mx-auto",
                    ),
                    class_name="container mx-auto px-4 py-16 sm:py-24",
                ),
                rx.el.div(
                    rx.el.h1("مقاله یافت نشد"),
                    rx.el.p("متاسفانه مقاله\u200cای با این شناسه وجود ندارد."),
                    rx.el.a("بازگشت به صفحه اصلی", href="/"),
                    class_name="text-center py-24",
                ),
            ),
            class_name="flex-grow",
        ),
        footer(),
        class_name="flex flex-col min-h-screen font-['Vazirmatn'] bg-white",
        dir="rtl",
    )