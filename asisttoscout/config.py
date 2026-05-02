from dataclasses import dataclass, field


@dataclass(slots=True)
class ScoutConfig:
    service_name: str = "Chatbots de WhatsApp"
    ideal_verticals: list[str] = field(
        default_factory=lambda: [
            "clinicas",
            "inmobiliarias",
            "restaurantes",
            "ecommerce",
            "servicios locales",
        ]
    )
    high_intent_keywords: list[str] = field(
        default_factory=lambda: [
            "automatizar whatsapp",
            "bot para whatsapp",
            "integrar whatsapp con crm",
            "no doy abasto whatsapp",
            "responder mensajes automatico",
        ]
    )
    urgency_keywords: list[str] = field(
        default_factory=lambda: ["urgente", "esta semana", "hoy", "asap", "ya"]
    )
    negative_keywords: list[str] = field(
        default_factory=lambda: ["empleo", "vacante", "curso gratis", "estudiante"]
    )
