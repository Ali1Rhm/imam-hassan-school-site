import reflex as rx


def footer() -> rx.Component:
    return rx.el.footer(
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.icon("school", class_name="h-8 w-8 text-emerald-600 ml-3"),
                    rx.el.span(
                        "هنرستان و دبیرستان امام حسن (ع)",
                        class_name="font-bold text-xl text-gray-800",
                    ),
                    class_name="flex items-center",
                ),
                rx.el.p(
                    "خیابان آموزش ۱۲۳، شهر دانش، ۴۵۶۷۸",
                    class_name="text-sm text-gray-600 mt-4",
                ),
                rx.el.p(
                    "contact@imamhassan.edu | (123) 456-7890",
                    class_name="text-sm text-gray-600",
                ),
                class_name="flex flex-col items-center text-center",
            ),
            rx.el.div(
                rx.el.a(
                    rx.icon("twitter", class_name="h-5 w-5"),
                    href="#",
                    class_name="text-gray-500 hover:text-emerald-600 transition-colors",
                ),
                rx.el.a(
                    rx.icon("facebook", class_name="h-5 w-5"),
                    href="#",
                    class_name="text-gray-500 hover:text-emerald-600 transition-colors",
                ),
                rx.el.a(
                    rx.icon("instagram", class_name="h-5 w-5"),
                    href="#",
                    class_name="text-gray-500 hover:text-emerald-600 transition-colors",
                ),
                class_name="flex items-center gap-4 mt-6",
            ),
            id="contact",
            class_name="container mx-auto px-4 py-16 flex flex-col items-center justify-center gap-6",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.p(
                    "© 2024 هنرستان و دبیرستان امام حسن (ع). تمام حقوق محفوظ است.",
                    class_name="text-sm text-gray-500",
                ),
                class_name="container mx-auto px-4 py-6 text-center border-t border-gray-200",
            )
        ),
        class_name="bg-gray-50",
    )