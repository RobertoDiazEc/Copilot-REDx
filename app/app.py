import reflex as rx
from app.state import State
from app.components.header import header_component
from app.components.hero import hero_section
from app.components.features import features_section
from app.components.benefits import benefits_section
from app.components.showcase import showcase_section
from app.components.footer import footer


def index() -> rx.Component:
    return rx.el.div(
        header_component(),
        rx.el.main(
            hero_section(),
            rx.el.div(
                features_section(),
                benefits_section(),
                showcase_section(),
                class_name="bg-white",
            ),
        ),
        footer(),
        class_name="font-['JetBrains_Mono'] bg-gray-50",
    )


app = rx.App(
    theme=rx.theme(appearance="light"),
    stylesheets=["/animations.css"],
    head_components=[
        rx.el.link(rel="preconnect", href="https://fonts.googleapis.com"),
        rx.el.link(rel="preconnect", href="https://fonts.gstatic.com", cross_origin=""),
        rx.el.link(
            href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500;600;700&display=swap",
            rel="stylesheet",
        ),
    ],
)
app.add_page(index, title="Microsoft Security Copilot")