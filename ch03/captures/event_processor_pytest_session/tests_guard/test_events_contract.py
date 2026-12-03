import json
from datetime import datetime

import pytest

from event_processor import process_events

MISSING = "input must be an object with an 'events' key"


def run(tmp_path, payload):
    inp = tmp_path / "in.json"
    inp.write_text(json.dumps(payload))
    return process_events(
        inp, tmp_path / "out.json",
        datetime(2024, 1, 15), datetime(2024, 1, 16),
    )


def test_missing_events_raises_value_error(tmp_path):
    with pytest.raises(ValueError, match=MISSING):
        run(tmp_path, {"not_events": []})


def test_empty_events_is_not_missing(tmp_path):
    with pytest.raises(ZeroDivisionError):
        run(tmp_path, {"events": []})
