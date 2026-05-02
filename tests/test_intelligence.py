from asisttoscout.config import ScoutConfig
from asisttoscout.intelligence import infer_intent


def test_infer_intent_high_with_urgency() -> None:
    intent, urgency, pain = infer_intent(
        "Necesito automatizar WhatsApp para mi negocio. Urgente", ScoutConfig()
    )
    assert intent == "high"
    assert urgency is True
    assert pain is not None


def test_infer_intent_negative_keyword_blocks() -> None:
    intent, urgency, pain = infer_intent("Busco curso gratis de whatsapp", ScoutConfig())
    assert intent == "none"
    assert urgency is False
    assert pain is None
