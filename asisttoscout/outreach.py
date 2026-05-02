def build_outreach_message(company: str | None, pain_point: str | None) -> str:
    target = company or "tu negocio"
    pain = pain_point or "la gestión de mensajes en WhatsApp"
    return (
        f"Hola, vi que en {target} podrían estar enfrentando {pain}. "
        "Ayudo a implementar chatbots de WhatsApp para responder más rápido, "
        "capturar leads y reducir carga operativa. "
        "Si te sirve, te comparto un flujo ejemplo en 10 minutos."
    )
