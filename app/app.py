import reflex as rx
from app.states.state import SchoolState
from app.components.navbar import navbar
from app.components.hero import hero
from app.components.about import about_section
from app.components.top_students import top_students_section
from app.components.news import news_section
from app.components.academics import academics_section
from app.components.organization import organization_section
from app.components.footer import footer
from app.pages.news_detail import news_detail_page


def index() -> rx.Component:
    return rx.el.main(
        navbar(),
        hero(),
        about_section(),
        top_students_section(),
        news_section(),
        academics_section(),
        organization_section(),
        footer(),
        class_name="font-['Vazirmatn'] bg-white",
        dir="rtl",
    )


app = rx.App(
    theme=rx.theme(appearance="light"),
    head_components=[
        rx.el.link(rel="preconnect", href="https://fonts.googleapis.com"),
        rx.el.link(rel="preconnect", href="https://fonts.gstatic.com", cross_origin=""),
        rx.el.link(
            href="https://fonts.googleapis.com/css2?family=Vazirmatn:wght@400;500;600;700;800&display=swap",
            rel="stylesheet",
        ),
    ],
)
app.add_page(index)
app.add_page(news_detail_page, route="/news/[id]", on_load=SchoolState.on_load)