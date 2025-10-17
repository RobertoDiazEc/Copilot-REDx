import reflex as rx
from typing import TypedDict, Literal


class NavItem(TypedDict):
    text: str
    href: str


class FeatureCard(TypedDict):
    category: str
    title: str
    description: str
    video_link_text: str
    announcement_link_text: str
    image_url: str


class AccordionItem(TypedDict):
    icon: str
    title: str
    content: str


class ScenarioCard(TypedDict):
    icon: str
    title: str
    description: str


class State(rx.State):
    active_tab: str = "Información general"
    nav_items: list[NavItem] = [
        {"text": "Seguridad de Microsoft", "href": "#"},
        {"text": "Por qué Seguridad de Microsoft", "href": "#"},
        {"text": "Soluciones", "href": "#"},
        {"text": "Productos", "href": "#"},
        {"text": "Más", "href": "#"},
    ]
    page_nav_items: list[str] = [
        "Información general",
        "Escenarios",
        "Integración",
        "Consultar los precios",
    ]
    active_accordion: int = 0
    feature_cards: list[FeatureCard] = [
        {
            "category": "Noticias",
            "title": "Anuncio de los agentes de Microsoft Security Copilot",
            "description": "Automatice las tareas de gran volumen con la asistencia de IA generativa adaptable que el equipo controla.",
            "video_link_text": "Ver el video",
            "announcement_link_text": "Leer el anuncio",
            "image_url": "/feature1.png",
        },
        {
            "category": "Informes",
            "title": "Seguridad para la era de la IA",
            "description": "Descubra las últimas conclusiones de nuestros expertos en seguridad y cómo la IA está transformando la defensa.",
            "video_link_text": "Ver el informe",
            "announcement_link_text": "Descargar PDF",
            "image_url": "/feature2.png",
        },
    ]
    benefit_tabs: list[str] = ["Ventajas", "Ver Copilot en acción"]
    active_benefit_tab: str = "Ventajas"
    accordion_items: list[AccordionItem] = [
        {
            "icon": "eye",
            "title": "Aprovechar lo que otros pierden",
            "content": "Resuma grandes señales de datos en información clave para reducir el ruido y use la ayuda y el análisis basados en IA en las identidades, dispositivos, datos, nubes y aplicaciones.",
        },
        {
            "icon": "zap",
            "title": "Responder más rápido",
            "content": "Analice incidentes de seguridad, identifique comportamientos maliciosos y obtenga información útil para una respuesta rápida y eficiente a las amenazas.",
        },
        {
            "icon": "users",
            "title": "Refuerce el conocimiento del equipo",
            "content": "Capacite a su equipo de seguridad con conocimientos y recomendaciones generados por IA, lo que les permite estar a la vanguardia de las amenazas en evolución.",
        },
    ]
    scenario_cards: list[ScenarioCard] = [
        {
            "icon": "shield-check",
            "title": "Operaciones de seguridad",
            "description": "Subir el nivel de los equipos",
        },
        {
            "icon": "settings-2",
            "title": "Administración de puntos de conexión",
            "description": "Aumentar la eficiencia de TI",
        },
        {
            "icon": "user-check",
            "title": "Identidad y acceso",
            "description": "Evaluar las directivas de acceso",
        },
        {
            "icon": "database",
            "title": "Seguridad de datos",
            "description": "Descubrir el riesgo de robo de los datos",
        },
    ]

    @rx.event
    def set_active_tab(self, tab: str):
        self.active_tab = tab

    @rx.event
    def set_active_benefit_tab(self, tab: str):
        self.active_benefit_tab = tab

    @rx.event
    def toggle_accordion(self, index: int):
        self.active_accordion = index if self.active_accordion != index else -1