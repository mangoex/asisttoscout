import json
from pathlib import Path

from asisttoscout.pipeline import run_batch


def test_run_batch_deduplicates_and_writes_summary(tmp_path: Path) -> None:
    input_path = tmp_path / "signals.jsonl"
    output_path = tmp_path / "leads.jsonl"
    summary_path = tmp_path / "summary.json"

    rows = [
        {
            "source": "x",
            "text": "automatizar whatsapp urgente",
            "url": "https://example.com/a",
            "author": "A",
            "company": "ACME",
        },
        {
            "source": "x",
            "text": "automatizar whatsapp urgente",
            "url": "https://example.com/a",
            "author": "A",
            "company": "ACME",
        },
    ]

    with input_path.open("w", encoding="utf-8") as f:
        for row in rows:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")

    count = run_batch(input_path, output_path, summary_path)

    assert count == 1
    assert output_path.exists()
    assert summary_path.exists()

    summary = json.loads(summary_path.read_text(encoding="utf-8"))
    assert summary["total_leads"] == 1
