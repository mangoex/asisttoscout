import json
from dataclasses import asdict
from pathlib import Path

from asisttoscout.config import ScoutConfig
from asisttoscout.intelligence import infer_intent
from asisttoscout.dedup import deduplicate_signals
from asisttoscout.models import Lead, Signal
from asisttoscout.reporting import build_summary
from asisttoscout.outreach import build_outreach_message
from asisttoscout.scoring import score_lead


def process_signal(signal: Signal, config: ScoutConfig) -> Lead | None:
    intent, urgency, pain = infer_intent(signal.text, config)
    if intent == "none":
        return None

    score = score_lead(
        intent_level=intent,
        urgency=urgency,
        has_company=bool(signal.company),
        has_author=bool(signal.author),
    )

    flags: list[str] = []
    if "@" in signal.text:
        flags.append("possible_personal_data")

    return Lead(
        source=signal.source,
        url=signal.url,
        summary=signal.text[:200],
        intent_level=intent,
        score=score,
        company=signal.company,
        author=signal.author,
        pain_point=pain,
        urgency=urgency,
        outreach_message=build_outreach_message(signal.company, pain),
        flags=flags,
    )


def run_batch(input_path: Path, output_path: Path, summary_path: Path | None = None) -> int:
    config = ScoutConfig()
    leads: list[Lead] = []

    signals: list[Signal] = []
    with input_path.open("r", encoding="utf-8") as f:
        for line in f:
            raw = json.loads(line)
            signals.append(Signal(**raw))

    for signal in deduplicate_signals(signals):
        lead = process_signal(signal, config)
        if lead is not None:
            leads.append(lead)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8") as f:
        for lead in sorted(leads, key=lambda x: x.score, reverse=True):
            f.write(json.dumps(asdict(lead), ensure_ascii=False) + "\n")

    if summary_path is not None:
        summary_path.parent.mkdir(parents=True, exist_ok=True)
        with summary_path.open("w", encoding="utf-8") as f:
            json.dump(build_summary(leads), f, ensure_ascii=False, indent=2)

    return len(leads)


def load_leads(path: Path) -> list[Lead]:
    leads: list[Lead] = []
    with path.open("r", encoding="utf-8") as f:
        for line in f:
            raw = json.loads(line)
            leads.append(Lead(**raw))
    return leads
