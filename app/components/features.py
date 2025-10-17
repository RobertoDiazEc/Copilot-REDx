import reflex as rx
from app.state import State


def feature_card(card: dict) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.p(
                card["category"],
                class_name="text-sm font-semibold text-teal-500 uppercase tracking-wider",
            ),
            rx.el.h3(card["title"], class_name="mt-4 text-2xl font-bold text-gray-800"),
            rx.el.p(card["description"], class_name="mt-3 text-base text-gray-600"),
            rx.el.div(
                rx.el.a(
                    card["video_link_text"],
                    rx.icon("arrow-right", class_name="ml-2 h-4 w-4"),
                    href="#",
                    class_name="mt-8 inline-flex items-center font-semibold text-teal-600 hover:text-teal-700 transition-colors group",
                ),
                rx.el.a(
                    card["announcement_link_text"],
                    rx.icon("arrow-right", class_name="ml-2 h-4 w-4"),
                    href="#",
                    class_name="mt-8 inline-flex items-center font-semibold text-teal-600 hover:text-teal-700 transition-colors group",
                ),
                class_name="flex items-center gap-6",
            ),
            class_name="p-8 lg:p-10 flex-1",
        ),
        rx.el.a(
            rx.el.div(
                rx.el.div(
                    rx.icon(
                        "play",
                        fill="white",
                        class_name="text-white h-12 w-12 group-hover:h-14 group-hover:w-14 transition-all duration-300 ease-out",
                    ),
                    class_name="w-24 h-24 flex items-center justify-center bg-black/20 rounded-full backdrop-blur-sm border-2 border-white/30 shadow-2xl group-hover:bg-black/30 transition-all duration-300 ease-out transform group-hover:scale-110",
                ),
                class_name="absolute inset-0 flex items-center justify-center bg-gradient-to-t from-black/50 to-transparent group-hover:from-black/60 transition-colors rounded-r-2xl",
            ),
            href="#",
            class_name="relative w-full lg:w-2/5 min-h-[280px] bg-gray-700 rounded-r-2xl bg-cover bg-center group",
            style={"background_image": f"url({card['image_url']})"},
        ),
        class_name="bg-white rounded-2xl shadow-lg overflow-hidden border border-gray-200/50 flex flex-col lg:flex-row hover:shadow-2xl transition-all duration-300 ease-out transform hover:-translate-y-1.5",
    )


def features_section() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.foreach(State.feature_cards, feature_card),
            class_name="grid gap-12 animate-fade-in-up",
        ),
        class_name="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-20 sm:py-28",
    )