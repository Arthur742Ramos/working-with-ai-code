import pytest

from rollout_policy import (
    load_plan, policy_violations, schema_accepts,
)


def test_proposal_satisfies_policy():
    plan = load_plan("deployment.json")
    assert schema_accepts(plan)
    assert policy_violations(plan) == []


@pytest.mark.parametrize("value", [0, 1])
def test_policy_accepts_allowed_values(value):
    plan = {"rollout": {"max_unavailable": value}}
    assert policy_violations(plan) == []


@pytest.mark.parametrize("value", [2, True])
def test_policy_rejects_disallowed_values(value):
    plan = {"rollout": {"max_unavailable": value}}
    assert policy_violations(plan) == [
        "max_unavailable must be 0 or 1"
    ]
