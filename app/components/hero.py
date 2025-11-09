import reflex as rx


def hero() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            class_name="absolute inset-0 bg-gradient-to-br from-gray-900/80 via-gray-900/60 to-emerald-900/30"
        ),
        rx.el.div(
            rx.el.div(
                "هنرستان و دبیرستان امام حسن (ع)",
                class_name="text-sm font-semibold text-emerald-300 bg-emerald-900/50 px-3 py-1 rounded-full w-fit",
            ),
            rx.el.h1(
                "پیوند دانش و مهارت، پلی به سوی آینده",
                class_name="mt-4 text-4xl font-extrabold tracking-tight text-white sm:text-5xl md:text-6xl",
            ),
            rx.el.p(
                "ما با ترکیب آموزش\u200cهای تخصصی فنی و دروس نظری، مسیری دوگانه برای موفقیت دانش\u200cآموزان در بازار کار و دانشگاه فراهم می\u200cآوریم. به جامعه نوآور و پویای ما بپیوندید.",
                class_name="mx-auto mt-6 max-w-2xl text-lg text-gray-200",
            ),
            rx.el.div(
                rx.el.a(
                    "بیشتر بدانید",
                    rx.icon("arrow-left", class_name="mr-2 h-5 w-5"),
                    href="#about",
                    class_name="inline-flex items-center justify-center rounded-lg bg-emerald-600 px-8 py-3 font-semibold text-white shadow-lg transition-all hover:bg-emerald-700 hover:shadow-emerald-300 transform hover:scale-105",
                ),
                rx.el.a(
                    "آخرین اخبار",
                    href="#news",
                    class_name="inline-flex items-center justify-center rounded-lg px-8 py-3 font-semibold text-white transition-all hover:bg-white/10",
                ),
                class_name="mt-10 flex items-center justify-center gap-4",
            ),
            class_name="relative z-10 mx-auto max-w-4xl px-4 text-center",
        ),
        class_name="relative flex h-[75vh] min-h-[500px] w-full items-center justify-center overflow-hidden bg-cover bg-center",
        style={"background_image": "url('/modern_iranian_professional.png')"},
    )