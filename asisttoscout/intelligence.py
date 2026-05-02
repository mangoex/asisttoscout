from asisttoscout.config import ScoutConfig


def infer_intent(text: str, config: ScoutConfig) -> tuple[str, bool, str | None]:
    lowered = text.lower()
    urgency = any(k in lowered for k in config.urgency_keywords)

    if any(k in lowered for k in config.negative_keywords):
        return "none", urgency, None

    high_hits = [k for k in config.high_intent_keywords if k in lowered]
    if high_hits:
        return "high", urgency, "Necesidad explícita de automatización en WhatsApp"

    if "whatsapp" in lowered and any(w in lowered for w in ["automatizar", "bot", "crm", "respuestas"]):
        return "medium", urgency, "Mención de problema compatible con solución"

    if "whatsapp" in lowered:
        return "low", urgency, "Mención general de WhatsApp"

    return "none", urgency, None
