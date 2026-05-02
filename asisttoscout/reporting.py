from collections import Counter

from asisttoscout.models import Lead


def build_summary(leads: list[Lead]) -> dict[str, object]:
    intents = Counter(lead.intent_level for lead in leads)
    sources = Counter(lead.source for lead in leads)
    avg_score = round(sum(l.score for l in leads) / len(leads), 2) if leads else 0.0

    return {
        "total_leads": len(leads),
        "avg_score": avg_score,
        "intent_distribution": dict(intents),
        "source_distribution": dict(sources),
    }
