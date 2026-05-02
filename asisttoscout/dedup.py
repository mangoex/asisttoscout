import hashlib
import re

from asisttoscout.models import Signal


def _normalize(text: str) -> str:
    return re.sub(r"\s+", " ", text.lower()).strip()


def signal_fingerprint(signal: Signal) -> str:
    payload = f"{signal.source}|{signal.url}|{_normalize(signal.text)}"
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def deduplicate_signals(signals: list[Signal]) -> list[Signal]:
    seen: set[str] = set()
    unique: list[Signal] = []
    for signal in signals:
        fp = signal_fingerprint(signal)
        if fp in seen:
            continue
        seen.add(fp)
        unique.append(signal)
    return unique
