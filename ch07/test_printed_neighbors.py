from validator import ValidationError, validate


def test_existing_types():
    schema = {
        "name": {"type": "str"},
        "enabled": {"type": "bool"},
        "port": {"type": "int"},
    }
    config = {"name": "api", "enabled": True, "port": 80}
    assert validate(config, schema) == []


def test_boolean_is_not_an_integer():
    schema = {"port": {"type": "int", "required": True}}
    assert validate({"port": True}, schema) == [
        ValidationError("port", "expected int")
    ]


def test_nested_missing_value():
    host = {"type": "str", "required": True}
    schema = {"db": {"type": "dict", "fields": {"host": host}}}
    assert validate({"db": {}}, schema) == [
        ValidationError("db.host", "missing required key")
    ]
