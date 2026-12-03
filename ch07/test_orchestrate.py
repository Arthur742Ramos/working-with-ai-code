import pytest

from orchestrate import ASSIGNMENTS, orchestrate, scripted_worker


def recording(worker):
    calls = []

    def ask(channel, feedback):
        calls.append((channel, feedback))
        return worker(channel, feedback)

    return calls, ask


def test_only_the_rejected_worker_is_redispatched():
    calls, ask = recording(scripted_worker)
    results = orchestrate(ask)
    assert results == {
        "email": {"retry_after_ms": 1000},
        "sms": {"retry_after_ms": 3000},
        "push": {"retry_after_ms": 2000},
    }
    assert calls == [
        ("email", None),
        ("sms", None),
        ("push", None),
        ("push", "expected 2000"),
    ]


def test_unresolved_rejection_stops_after_the_budget():
    def stubborn(channel, feedback):
        return {"retry_after_ms": ASSIGNMENTS[channel]}

    with pytest.raises(RuntimeError, match="unresolved"):
        orchestrate(stubborn, max_redispatch=1)


def test_zero_redispatch_budget_stops_at_first_rejection():
    calls, ask = recording(scripted_worker)
    with pytest.raises(RuntimeError, match="push"):
        orchestrate(ask, max_redispatch=0)
    assert len(calls) == 3


def test_malformed_handoff_fails_before_integration():
    def bad(channel, feedback):
        return {"retry_after_ms": "2000"}

    with pytest.raises(ValueError, match="bad handoff"):
        orchestrate(bad)
