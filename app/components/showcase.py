import reflex as rx
from app.state import State


def scenario_card(card: dict) -> rx.Component:
    return rx.el.a(
        rx.el.div(
            rx.icon(tag=card["icon"], class_name="h-8 w-8 text-teal-500 mb-4"),
            rx.el.h3(card["title"], class_name="font-semibold text-gray-900"),
            rx.el.p(card["description"], class_name="mt-1.5 text-sm text-gray-600"),
            rx.icon(
                "arrow_right",
                class_name="absolute bottom-6 right-6 h-6 w-6 text-gray-300 group-hover:text-teal-500 transition-colors duration-300 transform group-hover:translate-x-1",
            ),
            class_name="relative p-6 bg-white rounded-xl border border-gray-200 transition-all duration-300 h-full",
        ),
        href="#",
        class_name="block h-full hover:shadow-xl hover:border-teal-300 rounded-xl transition-all duration-300 group transform hover:-translate-y-1",
    )


def showcase_section() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.foreach(State.scenario_cards, scenario_card),
                class_name="grid sm:grid-cols-2 lg:grid-cols-4 gap-6 mb-20",
            ),
            rx.el.h2(
                "Empodera a los equipos de seguridad con ",
                rx.el.span("IA generativa", class_name="text-teal-500"),
                class_name="text-4xl md:text-5xl font-bold text-center text-gray-900 tracking-tight",
            ),
            rx.el.div(
                rx.el.div(
                    rx.el.div(
                        rx.icon("lock", class_name="h-8 w-8 text-white/20 mr-4"),
                        rx.el.div(
                            rx.el.div(class_name="w-20 h-2 bg-gray-500 rounded-full"),
                            rx.el.div(
                                class_name="w-32 h-2 bg-gray-600 rounded-full mt-2"
                            ),
                        ),
                        class_name="absolute top-8 left-8 flex items-center",
                    ),
                    rx.el.div(
                        rx.el.div(class_name="h-12 w-1.5 bg-teal-400 rounded-full"),
                        rx.el.div(class_name="h-8 w-1.5 bg-teal-500 ml-2 rounded-full"),
                        rx.el.div(
                            class_name="h-16 w-1.5 bg-teal-300 ml-2 rounded-full"
                        ),
                        class_name="absolute bottom-8 right-8 flex items-end",
                    ),
                    class_name="relative w-full aspect-[16/10] bg-gradient-to-br from-gray-800 to-gray-900 rounded-2xl shadow-2xl border-8 border-white bg-cover bg-center overflow-hidden",
                    style={
                        "background_image": "url('/showcase.png')",
                        "background_blend_mode": "overlay",
                    },
                ),
                class_name="mt-12 flex justify-center animate-fade-in-up animation-delay-300",
            ),
            class_name="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8",
        ),
        class_name="py-20 sm:py-28 bg-gray-50",
    )