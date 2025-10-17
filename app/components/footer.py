import reflex as rx


def footer_link_column(title, links):
    return rx.el.div(
        rx.el.h3(
            title,
            class_name="text-sm font-semibold text-gray-400 tracking-wider uppercase",
        ),
        rx.el.div(
            *[
                rx.el.a(
                    text,
                    href="#",
                    class_name="text-base text-gray-300 hover:text-white transition-colors",
                )
                for text in links
            ],
            class_name="mt-4 space-y-4",
        ),
    )


def footer() -> rx.Component:
    return rx.el.footer(
        rx.el.div(
            rx.el.div(
                footer_link_column(
                    "Explorar seguridad",
                    [
                        "Seguridad de Microsoft",
                        "Soluciones",
                        "Productos",
                        "Blog de seguridad",
                    ],
                ),
                footer_link_column(
                    "Soporte",
                    ["Contacto", "Documentación", "Estado del servicio", "Comunidad"],
                ),
                footer_link_column(
                    "Legal",
                    [
                        "Privacidad y cookies",
                        "Términos de uso",
                        "Marcas comerciales",
                        "Licencias",
                    ],
                ),
                footer_link_column(
                    "Recursos",
                    [
                        "Centro de confianza",
                        "Informes técnicos",
                        "Eventos",
                        "Capacitación",
                    ],
                ),
                class_name="grid grid-cols-2 md:grid-cols-4 gap-8",
            ),
            rx.el.div(
                rx.el.div(
                    rx.el.div(
                        footer_link("Contacto", "#"),
                        footer_link("Privacidad y cookies", "#"),
                        footer_link("Términos de uso", "#"),
                        footer_link("Marcas comerciales", "#"),
                        class_name="flex flex-wrap gap-x-6 gap-y-2 text-sm",
                    ),
                    rx.el.p(
                        "© Microsoft 2024",
                        class_name="text-sm text-gray-500 mt-4 md:mt-0",
                    ),
                ),
                rx.el.div(
                    rx.el.a(
                        rx.icon("globe", class_name="h-5 w-5 mr-2"),
                        "Español (México)",
                        href="#",
                        class_name="flex items-center text-sm text-gray-400 hover:text-white transition-colors",
                    )
                ),
                class_name="mt-12 border-t border-gray-700 pt-8 flex flex-col-reverse md:flex-row justify-between items-center gap-6",
            ),
            class_name="max-w-7xl mx-auto py-12 px-4 sm:px-6 lg:px-8",
        ),
        class_name="bg-[#0a192f] text-white",
    )


def footer_link(text: str, href: str) -> rx.Component:
    return rx.el.a(
        text, href=href, class_name="text-gray-400 hover:text-white transition-colors"
    )