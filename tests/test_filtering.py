from asisttoscout.filtering import filter_leads
from asisttoscout.models import Lead


def _lead(summary: str, company: str, score: int) -> Lead:
    return Lead(
        source="x",
        url="https://example.com",
        summary=summary,
        intent_level="high",
        score=score,
        company=company,
        author="A",
        pain_point="pain",
        urgency=False,
        outreach_message=f"Mensaje para {company}",
        flags=[],
    )


def test_filter_vertical_and_limit() -> None:
    leads = [
        _lead("Clínica dental busca bot de WhatsApp en Culiacán", "Dental Uno", 90),
        _lead("Restaurante pide automatizar WhatsApp", "Food Dos", 80),
    ]
    result = filter_leads(leads, vertical="dental", city="culiacán", limit=10)
    assert len(result) == 1
    assert result[0].company == "Dental Uno"
