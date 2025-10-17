import reflex as rx
from app.state import State


def nav_item(text: str, href: str, is_page_nav: bool = False) -> rx.Component:
    return rx.el.a(
        rx.el.p(
            text,
            class_name=rx.cond(
                is_page_nav,
                rx.cond(
                    State.active_tab == text,
                    "text-teal-500 font-semibold border-b-2 border-teal-500 pb-3.5",
                    "text-gray-600 hover:text-gray-900 pb-3.5 border-b-2 border-transparent transition-colors duration-200",
                ),
                "text-gray-700 hover:text-teal-500",
            ),
        ),
        href=href,
        on_click=lambda: rx.cond(is_page_nav, State.set_active_tab(text), rx.noop()),
        class_name="text-sm font-medium",
    )


def header_component() -> rx.Component:
    return rx.el.header(
        rx.el.div(
            rx.el.p(
                "Aborda tareas de seguridad de alto volumen con los agentes de Microsoft Security Copilot, ahora en vista previa. ",
                rx.el.a(
                    "Leer el anuncio ",
                    rx.icon("arrow_right", class_name="inline-block ml-1"),
                    href="#",
                    class_name="font-semibold text-white hover:underline",
                ),
                class_name="text-center text-sm",
            ),
            class_name="bg-gray-900 text-gray-200 py-2.5 px-4",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.a(
                    rx.icon("shield-half", class_name="text-teal-400 h-8 w-8"), href="#"
                ),
                rx.el.span(
                    "Microsoft", class_name="text-xl font-semibold text-gray-800 ml-2"
                ),
                class_name="flex items-center",
            ),
            rx.el.nav(
                rx.foreach(
                    State.nav_items, lambda item: nav_item(item["text"], item["href"])
                ),
                class_name="hidden lg:flex items-center gap-8",
            ),
            rx.el.div(
                rx.icon(
                    "search",
                    class_name="h-5 w-5 text-gray-600 hover:text-teal-500 cursor-pointer transition-colors",
                ),
                rx.icon(
                    "menu",
                    class_name="h-6 w-6 text-gray-600 hover:text-teal-500 cursor-pointer lg:hidden",
                ),
                class_name="flex items-center gap-5",
            ),
            class_name="flex items-center justify-between max-w-[90rem] mx-auto px-4 sm:px-6 lg:px-8 py-4",
        ),
        rx.el.div(
            rx.el.nav(
                rx.el.div(
                    rx.foreach(
                        State.page_nav_items,
                        lambda item: nav_item(item, "#", is_page_nav=True),
                    ),
                    class_name="flex items-center gap-10",
                ),
                rx.el.a(
                    "Ponerse en contacto con el equipo de ventas",
                    href="#",
                    class_name="text-sm font-medium text-gray-700 border border-gray-300 px-5 py-2.5 rounded-md hover:bg-gray-100 hover:border-gray-400 hover:text-gray-900 transition-all duration-300 shadow-sm hover:shadow-md",
                ),
                class_name="hidden lg:flex items-center justify-between w-full",
            ),
            class_name="border-b border-gray-200 w-full flex justify-center px-4 sm:px-6 lg:px-8",
        ),
        class_name="sticky top-0 bg-white/90 backdrop-blur-lg z-50 shadow-sm animate-fade-in-down",
    )