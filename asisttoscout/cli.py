import argparse
import json
from dataclasses import asdict
from pathlib import Path

from asisttoscout.filtering import filter_leads
from asisttoscout.pipeline import load_leads, run_batch


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="AsisttoScout CLI")
    sub = parser.add_subparsers(dest="command", required=True)

    run_cmd = sub.add_parser("run", help="Procesa señales y genera leads")
    run_cmd.add_argument("--input", required=True, help="Ruta a JSONL de señales")
    run_cmd.add_argument("--output", required=True, help="Ruta de salida JSONL de leads")
    run_cmd.add_argument("--summary", required=False, help="Ruta opcional para resumen JSON")

    prospect_cmd = sub.add_parser("prospect", help="Filtra y prioriza leads existentes")
    prospect_cmd.add_argument("--leads", required=True, help="Ruta a JSONL de leads")
    prospect_cmd.add_argument("--output", required=True, help="Ruta de salida de prospectos")
    prospect_cmd.add_argument("--vertical", required=False, help="Vertical (ej. dentista)")
    prospect_cmd.add_argument("--city", required=False, help="Ciudad (ej. culiacan)")
    prospect_cmd.add_argument("--limit", required=False, type=int, default=10, help="Máximo de prospectos")

    return parser


def main() -> None:
    parser = _build_parser()
    args = parser.parse_args()

    if args.command == "run":
        summary = Path(args.summary) if args.summary else None
        count = run_batch(Path(args.input), Path(args.output), summary)
        print(f"Leads generados: {count}")
        return

    if args.command == "prospect":
        leads = load_leads(Path(args.leads))
        selected = filter_leads(
            leads,
            vertical=args.vertical,
            city=args.city,
            limit=args.limit,
        )
        out = Path(args.output)
        out.parent.mkdir(parents=True, exist_ok=True)
        with out.open("w", encoding="utf-8") as f:
            for lead in selected:
                f.write(json.dumps(asdict(lead), ensure_ascii=False) + "\n")
        print(f"Prospectos seleccionados: {len(selected)}")


if __name__ == "__main__":
    main()
