import reflex as rx


def hero_section() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.el.h1(
                    "Microsoft Security",
                    rx.el.span(" Copilot", class_name="text-[#00f0d0]"),
                    class_name="text-5xl md:text-7xl font-bold text-white tracking-tighter text-shadow-lg",
                ),
                rx.el.p(
                    "Proteja a su organización a la velocidad y escala de la IA con un asistente impulsado por IA generativa para las operaciones diarias en seguridad y TI.",
                    class_name="mt-6 text-lg md:text-xl text-gray-200 max-w-2xl text-shadow",
                ),
                rx.el.div(
                    rx.el.button(
                        "Consultar los precios",
                        class_name="px-8 py-4 bg-[#00edc6] text-black font-semibold rounded-md shadow-lg hover:bg-white transition-all duration-300 transform hover:scale-105 hover:shadow-xl",
                    ),
                    rx.el.button(
                        "Ponerse en contacto con ventas",
                        class_name="px-8 py-4 bg-transparent border-2 border-gray-400 text-white font-semibold rounded-md hover:bg-white/10 hover:border-white transition-all duration-300",
                    ),
                    class_name="mt-10 flex flex-col sm:flex-row gap-4",
                ),
                class_name="z-10 animate-fade-in-up",
            ),
            rx.el.div(
                rx.el.div(
                    rx.el.div(
                        rx.el.div(
                            rx.icon(
                                "shield-check", class_name="h-16 w-16 text-teal-300"
                            ),
                            class_name="absolute inset-0 flex items-center justify-center animate-pulse animation-delay-300",
                        ),
                        class_name="relative w-40 h-40 bg-gradient-to-br from-teal-500/20 to-purple-600/20 rounded-full shadow-2xl border border-white/10 backdrop-blur-md",
                    ),
                    rx.el.div(
                        rx.el.p(
                            "Status: Nominal",
                            class_name="text-xs text-teal-300 font-semibold",
                        ),
                        class_name="absolute top-8 left-0 bg-white/5 p-3 rounded-lg backdrop-blur-sm border border-white/10 shadow-lg",
                    ),
                    rx.el.div(
                        rx.icon("bar-chart", class_name="h-5 w-5 text-white/50"),
                        rx.el.div(
                            class_name="w-10 h-1 bg-purple-400/50 rounded-full ml-2"
                        ),
                        class_name="absolute top-16 right-0 bg-white/5 p-3 rounded-lg backdrop-blur-sm border border-white/10 shadow-lg flex items-center",
                    ),
                    rx.el.div(
                        rx.el.div(class_name="w-2 h-8 bg-teal-400/60 rounded-full"),
                        rx.el.div(
                            class_name="w-2 h-12 bg-teal-400/80 rounded-full ml-1.5"
                        ),
                        rx.el.div(
                            class_name="w-2 h-6 bg-teal-400/50 rounded-full ml-1.5"
                        ),
                        class_name="absolute bottom-12 left-4 flex items-end",
                    ),
                    rx.el.div(
                        rx.el.div(
                            class_name="w-10 h-10 rounded-full border-2 border-purple-400/70 flex items-center justify-center"
                        ),
                        rx.icon("check", class_name="h-4 w-4 text-purple-300"),
                        class_name="absolute bottom-8 right-8 flex items-center",
                    ),
                    class_name="relative flex items-center justify-center w-full aspect-[4/3] scale-90 md:scale-100",
                ),
                class_name="hidden lg:block relative animate-fade-in-up animation-delay-300",
            ),
            class_name="max-w-[90rem] mx-auto px-4 sm:px-6 lg:px-8 py-24 md:py-32 grid lg:grid-cols-2 gap-20 items-center",
        ),
        class_name="relative bg-gradient-to-br from-[#0a192f] via-[#11274d] to-[#432371] overflow-hidden",
    )