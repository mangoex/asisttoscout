from dataclasses import dataclass, field
from datetime import UTC, datetime


@dataclass(slots=True)
class Signal:
    source: str
    text: str
    url: str
    author: str | None = None
    company: str | None = None
    captured_at: str = field(default_factory=lambda: datetime.now(UTC).isoformat())


@dataclass(slots=True)
class Lead:
    source: str
    url: str
    summary: str
    intent_level: str
    score: int
    company: str | None
    author: str | None
    pain_point: str | None
    urgency: bool
    outreach_message: str
    flags: list[str]
