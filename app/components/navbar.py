import reflex as rx
from app.states.state import SchoolState


def login_dialog() -> rx.Component:
    return rx.el.div(
        rx.radix.primitives.dialog.root(
            rx.radix.primitives.dialog.trigger(
                rx.el.button(
                    "ورود",
                    class_name="bg-blue-600 text-white font-semibold px-5 py-2.5 rounded-lg hover:bg-blue-700 transition-all shadow-sm hover:shadow-md transform hover:-translate-y-0.5",
                )
            ),
            rx.radix.primitives.dialog.portal(
                rx.radix.primitives.dialog.overlay(
                    class_name="fixed inset-0 bg-black/50 backdrop-blur-sm z-40 data-[state=open]:animate-in data-[state=open]:fade-in-0 data-[state=closed]:animate-out data-[state=closed]:fade-out-0"
                ),
                rx.radix.primitives.dialog.content(
                    rx.radix.primitives.dialog.title(
                        "ورود به سامانه",
                        class_name="text-xl font-bold text-gray-900 mb-4 text-right",
                    ),
                    rx.radix.primitives.dialog.description(
                        "این بخش به زودی فعال خواهد شد.",
                        class_name="text-base text-gray-600 mb-6 text-right",
                    ),
                    rx.el.div(
                        rx.radix.primitives.dialog.close(
                            rx.el.button(
                                "بستن",
                                class_name="bg-gray-200 text-gray-800 font-semibold py-2 px-4 rounded-lg hover:bg-gray-300 transition-colors",
                            )
                        ),
                        class_name="flex justify-end gap-3 pt-4 border-t",
                    ),
                    class_name="fixed text-right top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 bg-white rounded-xl shadow-2xl p-6 w-full max-w-sm z-50 data-[state=open]:animate-in data-[state=open]:fade-in-0 data-[state=open]:zoom-in-95 data-[state=open]:slide-in-from-top-[48%] data-[state=open]:slide-in-from-left-1/2 data-[state=closed]:animate-out data-[state=closed]:fade-out-0 data-[state=closed]:zoom-out-95 data-[state=closed]:slide-out-to-top-[48%] data-[state=closed]:slide-out-to-left-1/2",
                ),
            ),
            open=SchoolState.show_login_dialog,
            on_open_change=SchoolState.toggle_login_dialog,
        )
    )


def navbar() -> rx.Component:
    return rx.el.header(
        rx.el.div(
            rx.el.div(
                rx.icon("school", class_name="h-8 w-8 text-emerald-600 ml-3"),
                rx.el.div(
                    rx.el.span(
                        "هنرستان و دبیرستان امام حسن (ع)",
                        class_name="font-bold text-lg text-gray-800",
                    ),
                    rx.el.span(
                        "آموزش و پرورش ناحیه 2 تبریز",
                        class_name="text-xs text-gray-500 font-medium",
                    ),
                    class_name="flex flex-col",
                ),
                class_name="flex items-center",
            ),
            rx.el.nav(
                rx.el.a(
                    "درباره ما",
                    href="#about",
                    class_name="text-gray-600 hover:text-emerald-600 font-medium transition-colors",
                ),
                rx.el.a(
                    "اخبار",
                    href="#news",
                    class_name="text-gray-600 hover:text-emerald-600 font-medium transition-colors",
                ),
                rx.el.a(
                    "رشته\u200cها",
                    href="#academics",
                    class_name="text-gray-600 hover:text-emerald-600 font-medium transition-colors",
                ),
                rx.el.a(
                    "کادر آموزشی",
                    href="#organization",
                    class_name="text-gray-600 hover:text-emerald-600 font-medium transition-colors",
                ),
                class_name="hidden md:flex items-center gap-8",
            ),
            rx.el.div(login_dialog(), class_name="flex items-center gap-4"),
            class_name="flex items-center justify-between container mx-auto px-4 py-3",
        ),
        class_name="sticky top-0 z-50 w-full bg-white/80 backdrop-blur-md border-b border-gray-200 transition-all duration-300",
    )