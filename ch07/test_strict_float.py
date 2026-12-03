import pytest
from validator import ValidationError, validate


class DerivedFloat(float):
    pass


def test_accepts_builtin_float():
    schema = {"ratio": {"type": "float", "required": True}}
    assert validate({"ratio": 0.5}, schema) == []


@pytest.mark.parametrize("bad", [
    1, True, "0.5", DerivedFloat(0.5),
])
def test_rejects_non_float(bad):
    schema = {"ratio": {"type": "float", "required": True}}
    assert validate({"ratio": bad}, schema) == [
        ValidationError("ratio", "expected float")
    ]
