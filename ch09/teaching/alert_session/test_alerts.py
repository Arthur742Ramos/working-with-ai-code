"""Check that send_alert routes through http_client.call."""

import importlib
import importlib.util
import sys
from types import ModuleType, SimpleNamespace
from unittest.mock import patch

# The starting alerts.py imports requests. Replace it with
# an offline stub so no test can reach a live endpoint.
requests_stub = ModuleType("requests")
requests_stub.post = lambda *args, **kwargs: (
    SimpleNamespace(status_code=200)
)
sys.modules["requests"] = requests_stub

import alerts
import http_client
from alerts import ALERTS_URL
from http_client import Response


def observe_shared_call(module=None):
    calls = []

    def fake_call(method, url, *, json):
        calls.append((method, url, json))
        return Response(200, {"ok": True})

    with patch.object(http_client, "call", fake_call):
        if module is None:
            module = importlib.reload(alerts)
        accepted = module.send_alert("disk 90% full")
    return accepted, calls


def assert_exact_shared_call(accepted, calls):
    assert accepted is True
    assert calls == [
        ("POST", ALERTS_URL, {"text": "disk 90% full"})
    ], (
        "send_alert must route method, URL, and JSON "
        "through http_client.call"
    )


def test_send_alert_calls_shared_client():
    try:
        accepted, calls = observe_shared_call()
        assert_exact_shared_call(accepted, calls)
    finally:
        importlib.reload(alerts)


def test_module_qualified_call_is_accepted(tmp_path):
    source = tmp_path / "qualified_alerts.py"
    source.write_text(
        "import http_client\n\n"
        f'ALERTS_URL = "{ALERTS_URL}"\n\n\n'
        "def send_alert(message):\n"
        "    response = http_client.call(\n"
        '        "POST", ALERTS_URL,\n'
        '        json={"text": message},\n'
        "    )\n"
        "    return response.status < 400\n",
        encoding="utf-8",
    )
    spec = importlib.util.spec_from_file_location(
        "qualified_alerts", source
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)

    accepted, calls = observe_shared_call(module)
    assert_exact_shared_call(accepted, calls)
