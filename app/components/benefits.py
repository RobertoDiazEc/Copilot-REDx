import reflex as rx
from app.state import State


def benefit_tab_button(text: str) -> rx.Component:
    is_active = State.active_benefit_tab == text
    return rx.el.button(
        text,
        on_click=State.set_active_benefit_tab(text),
        class_name=rx.cond(
            is_active,
            "px-5 py-2.5 text-sm font-semibold text-white bg-teal-600 rounded-full shadow-md",
            "px-5 py-2.5 text-sm font-semibold text-gray-700 hover:bg-gray-200/70 rounded-full",
        ),
        transition="all 0.3s ease-out",
    )


def accordion_item(item: dict, index: int) -> rx.Component:
    is_open = State.active_accordion == index
    return rx.el.div(
        rx.el.button(
            rx.el.div(
                rx.icon(
                    tag=item["icon"],
                    class_name="h-6 w-6 text-teal-500 transition-transform duration-300",
                    transform=rx.cond(is_open, "rotate(15deg)", ""),
                ),
                rx.el.h4(
                    item["title"],
                    class_name="text-xl font-semibold text-gray-800 text-left ml-4",
                ),
                class_name="flex items-center",
            ),
            rx.el.div(
                rx.icon(
                    tag="plus",
                    class_name="h-5 w-5 text-gray-400 absolute transition-opacity",
                    opacity=rx.cond(is_open, "0", "1"),
                ),
                rx.icon(
                    tag="minus",
                    class_name="h-5 w-5 text-gray-500 absolute transition-opacity",
                    opacity=rx.cond(is_open, "1", "0"),
                ),
                class_name="relative h-6 w-6 flex items-center justify-center",
            ),
            on_click=State.toggle_accordion(index),
            class_name="w-full flex justify-between items-center py-6 focus:outline-none",
        ),
        rx.el.div(
            rx.el.p(item["content"], class_name="text-gray-600 pb-6 text-base ml-10"),
            class_name=rx.cond(is_open, "max-h-96 opacity-100", "max-h-0 opacity-0"),
            transition="all 0.5s ease-in-out",
            overflow="hidden",
        ),
        class_name="border-b-2 border-gray-200",
    )


def benefits_section() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.div(
                        rx.foreach(State.benefit_tabs, benefit_tab_button),
                        class_name="flex gap-3 p-2 bg-gray-100 rounded-full w-fit shadow-inner",
                    ),
                    rx.el.div(
                        rx.foreach(State.accordion_items, accordion_item),
                        class_name="mt-10 max-w-3xl",
                    ),
                    class_name="flex-1",
                ),
                rx.el.div(
                    rx.el.div(
                        rx.el.div(
                            rx.icon(
                                "shield-check",
                                class_name="h-20 w-20 text-white opacity-10",
                            ),
                            class_name="absolute -bottom-8 -right-8",
                        ),
                        rx.el.div(
                            rx.el.p(
                                "Threat Intelligence",
                                class_name="text-lg font-bold text-white",
                            ),
                            rx.el.div(
                                rx.el.div(
                                    class_name="w-full h-2 bg-teal-400/50 rounded-full"
                                ),
                                rx.el.div(
                                    class_name="w-2/3 h-2 bg-purple-400/50 rounded-full mt-2"
                                ),
                                class_name="mt-4",
                            ),
                            class_name="absolute top-8 left-8 bg-black/20 p-4 rounded-lg backdrop-blur-sm border border-white/10",
                        ),
                        class_name="relative w-full aspect-square bg-gradient-to-br from-gray-700 to-gray-900 rounded-2xl shadow-lg border-4 border-white overflow-hidden",
                        style={
                            "background_image": "url('/benefits.png')",
                            "background_blend_mode": "overlay",
                        },
                    ),
                    class_name="hidden lg:flex flex-1 items-center justify-center p-8",
                ),
                class_name="flex flex-col lg:flex-row gap-12 lg:gap-20 animate-fade-in-up",
            ),
            class_name="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-20 sm:py-28",
        )
    )