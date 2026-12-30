from pathlib import Path
from types import SimpleNamespace

import pytest

from pinbench import prices, runner


@pytest.mark.parametrize("role", ["incumbent", "candidate", "judge"])
def test_refuses_redirect_before_budget_or_provider_calls(role):
    table = prices.load(Path(__file__).resolve().parents[1] / "examples" / "prices.yaml")
    pins = {"incumbent": "gpt-5-mini", "candidate": "gpt-5-nano", "judge": "claude-sonnet-5-5"}
    pins[role] = "gemini-4-argon"
    suite = SimpleNamespace(judge=SimpleNamespace(model=pins["judge"]))
    with pytest.raises(runner.PlanRefused, match="gemini-4-argon redirects to gemini-4-carbon from 2026-12-15"):
        runner.plan(suite, pins["incumbent"], pins["candidate"], table)


def test_unknown_id_still_reports_missing_price():
    with pytest.raises(runner.PlanRefused, match="no price row for 'unknown'"):
        runner.plan(SimpleNamespace(judge=None), "unknown", "unused", prices.Prices(1, "", {}))
