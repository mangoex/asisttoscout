from asisttoscout.models import Lead


def filter_leads(
    leads: list[Lead],
    vertical: str | None = None,
    city: str | None = None,
    limit: int | None = None,
) -> list[Lead]:
    def matches(lead: Lead) -> bool:
        blob = " ".join(
            part.lower()
            for part in [lead.summary, lead.company or "", lead.outreach_message]
            if part
        )
        if vertical and vertical.lower() not in blob:
            return False
        if city and city.lower() not in blob:
            return False
        return True

    filtered = [lead for lead in leads if matches(lead)]
    filtered.sort(key=lambda x: x.score, reverse=True)
    if limit is not None:
        return filtered[:limit]
    return filtered
