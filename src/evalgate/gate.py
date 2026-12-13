"""The gate: compare a results dict to per-metric thresholds and decide pass/fail.

A threshold spec is a mapping ``metric -> rule``. A rule is either a number (treated as a minimum)
or an object with ``min`` and/or ``max``. A metric named in the thresholds but missing from the
results fails the gate, so a dropped metric can never silently pass.
"""

from __future__ import annotations

from dataclasses import dataclass

Number = float | int
Rule = Number | dict[str, Number]


@dataclass(frozen=True)
class Check:
    metric: str
    value: float | None
    rule: str
    passed: bool
    detail: str


@dataclass(frozen=True)
class GateReport:
    checks: tuple[Check, ...]

    @property
    def passed(self) -> bool:
        return len(self.checks) > 0 and all(c.passed for c in self.checks)

    @property
    def failures(self) -> tuple[Check, ...]:
        return tuple(c for c in self.checks if not c.passed)


def _bounds(rule: Rule) -> tuple[float | None, float | None]:
    if isinstance(rule, dict):
        lo = rule.get("min")
        hi = rule.get("max")
        return (None if lo is None else float(lo), None if hi is None else float(hi))
    return (float(rule), None)  # bare number == minimum


def _rule_text(lo: float | None, hi: float | None) -> str:
    if lo is not None and hi is not None:
        return f"{lo:g} <= x <= {hi:g}"
    if lo is not None:
        return f"x >= {lo:g}"
    if hi is not None:
        return f"x <= {hi:g}"
    return "no bound"


def evaluate(results: dict[str, Number], thresholds: dict[str, Rule]) -> GateReport:
    if not thresholds:
        raise ValueError("no thresholds given: the gate would pass vacuously")
    checks: list[Check] = []
    for metric, rule in thresholds.items():
        lo, hi = _bounds(rule)
        text = _rule_text(lo, hi)
        if metric not in results:
            checks.append(Check(metric, None, text, False, "missing from results"))
            continue
        value = float(results[metric])
        reasons: list[str] = []
        if lo is not None and value < lo:
            reasons.append(f"{value:g} < min {lo:g}")
        if hi is not None and value > hi:
            reasons.append(f"{value:g} > max {hi:g}")
        checks.append(Check(metric, value, text, not reasons, "ok" if not reasons else "; ".join(reasons)))
    return GateReport(tuple(checks))
