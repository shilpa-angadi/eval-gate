"""Command line: ``evalgate check --results results.json --thresholds thresholds.json``.

Stdlib only (argparse + json), so it installs with no dependencies and runs fast in CI.
Exits 1 when the gate fails, 0 when it passes.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from evalgate.gate import GateReport, evaluate


def _load(path: str) -> dict[str, object]:
    data = json.loads(Path(path).read_text())
    if not isinstance(data, dict):
        raise SystemExit(f"{path}: expected a JSON object, got {type(data).__name__}")
    return data


def _render(report: GateReport) -> str:
    width = max((len(c.metric) for c in report.checks), default=6)
    lines = []
    for c in report.checks:
        mark = "PASS" if c.passed else "FAIL"
        val = "—" if c.value is None else f"{c.value:g}"
        lines.append(f"  [{mark}] {c.metric:<{width}}  {val:>10}  ({c.rule}){'' if c.passed else '  <- ' + c.detail}")
    verdict = "GATE PASSED" if report.passed else "GATE FAILED"
    return "\n".join(lines) + f"\n{verdict} ({len(report.failures)} of {len(report.checks)} failing)"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="evalgate", description="Fail when metrics regress past thresholds.")
    sub = parser.add_subparsers(dest="command", required=True)
    chk = sub.add_parser("check", help="check a results file against a thresholds file")
    chk.add_argument("--results", required=True, help="path to results JSON (metric -> value)")
    chk.add_argument("--thresholds", required=True, help="path to thresholds JSON")
    chk.add_argument("--json", action="store_true", help="print the report as JSON instead of a table")
    args = parser.parse_args(argv)

    results = _load(args.results)
    thresholds = _load(args.thresholds)
    report = evaluate(results, thresholds)  # type: ignore[arg-type]

    if args.json:
        print(
            json.dumps(
                {
                    "passed": report.passed,
                    "checks": [
                        {"metric": c.metric, "value": c.value, "rule": c.rule, "passed": c.passed, "detail": c.detail}
                        for c in report.checks
                    ],
                },
                indent=2,
            )
        )
    else:
        print(_render(report))
    return 0 if report.passed else 1


if __name__ == "__main__":
    sys.exit(main())
