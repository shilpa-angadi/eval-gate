"""Gate logic: min/max, bare-number shorthand, missing metrics, empty thresholds."""

from __future__ import annotations

import pytest

from evalgate.gate import evaluate


def test_passes_when_all_within_bounds() -> None:
    r = evaluate({"acc": 0.9, "lat": 100}, {"acc": {"min": 0.8}, "lat": {"max": 200}})
    assert r.passed
    assert r.failures == ()


def test_fails_below_min() -> None:
    r = evaluate({"acc": 0.7}, {"acc": {"min": 0.8}})
    assert not r.passed
    assert "0.7 < min 0.8" in r.failures[0].detail


def test_fails_above_max() -> None:
    r = evaluate({"lat": 300}, {"lat": {"max": 200}})
    assert not r.passed
    assert "300 > max 200" in r.failures[0].detail


def test_bare_number_is_a_minimum() -> None:
    assert evaluate({"acc": 0.9}, {"acc": 0.8}).passed
    assert not evaluate({"acc": 0.5}, {"acc": 0.8}).passed


def test_missing_metric_fails_not_passes() -> None:
    r = evaluate({"other": 1.0}, {"acc": {"min": 0.8}})
    assert not r.passed
    assert r.failures[0].detail == "missing from results"


def test_range_rule() -> None:
    assert evaluate({"x": 5}, {"x": {"min": 1, "max": 10}}).passed
    assert not evaluate({"x": 50}, {"x": {"min": 1, "max": 10}}).passed


def test_empty_thresholds_raises() -> None:
    with pytest.raises(ValueError, match="vacuously"):
        evaluate({"a": 1}, {})
