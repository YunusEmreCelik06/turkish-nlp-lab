"""Command line interface. Standard library only, no API credentials."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from dataclasses import asdict
from .nlp import predict
from .evaluation import evaluate, make_llm_prompt, load_dataset
from .nlp import normalize


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Turkish intent classification educational toolkit")
    commands = parser.add_subparsers(dest="command", required=True)
    classify = commands.add_parser("classify", help="Classify one Turkish utterance")
    classify.add_argument("text")
    ev = commands.add_parser("evaluate", help="Score baseline or imported LLM predictions")
    ev.add_argument("--dataset", type=Path, default=Path("data/test.csv"))
    ev.add_argument("--out", type=Path, default=Path("reports/baseline"))
    ev.add_argument("--predictions", type=Path)
    ev.add_argument("--provider", help="Actual model/provider name for imported predictions")
    prompt = commands.add_parser("llm-prompt", help="Export dataset without reference labels")
    prompt.add_argument("--dataset", type=Path, default=Path("data/test.csv"))
    prompt.add_argument("--out", type=Path, default=Path("reports/llm_prompt.txt"))
    check = commands.add_parser("check-data", help="Check data quality and split overlap")
    check.add_argument("--dev", type=Path, default=Path("data/dev.csv"))
    check.add_argument("--test", type=Path, default=Path("data/test.csv"))
    args = parser.parse_args(argv)
    try:
        if args.command == "classify":
            print(json.dumps(asdict(predict(args.text)), ensure_ascii=False, indent=2))
        elif args.command == "evaluate":
            if args.predictions and args.out == Path("reports/baseline"):
                raise ValueError("Use a distinct --out directory for imported LLM results.")
            if args.provider and not args.predictions:
                raise ValueError("--provider requires --predictions.")
            report = evaluate(args.dataset, args.out, args.predictions, args.provider)
            print(f"{report['source']}: {report['correct']}/{report['examples']} correct; "
                  f"accuracy={report['accuracy']:.2%}; macro-F1={report['macro_f1']:.2%}")
            print(f"Reports: {args.out}")
        elif args.command == "llm-prompt":
            args.out.parent.mkdir(parents=True, exist_ok=True)
            args.out.write_text(make_llm_prompt(args.dataset), encoding="utf-8")
            print(f"Unlabeled prompt: {args.out}")
        else:
            dev, test = load_dataset(args.dev), load_dataset(args.test)
            if {r["id"] for r in dev} & {r["id"] for r in test}:
                raise ValueError("Development and test IDs overlap.")
            if {normalize(r["text"]) for r in dev} & {normalize(r["text"]) for r in test}:
                raise ValueError("Development and test normalized texts overlap.")
            print(f"Valid splits: {len(dev)} dev, {len(test)} test; no exact normalized overlap.")
        return 0
    except (ValueError, OSError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
