"""Check the limiter during an outage and healthy storage."""
import io
import logging
import os
import sys
from types import SimpleNamespace

if len(sys.argv) != 2 or sys.argv[1] not in (
    "outage", "healthy"
):
    raise SystemExit("Choose outage or healthy")

outage = sys.argv[1] == "outage"
os.environ["REDIS_URL"] = (
    "redis://127.0.0.1:1/0" if outage else "memory://"
)

# Set REDIS_URL before importing the application.
import app

app.app.config.update(LOGIN_DISABLED=True, TESTING=False)
app.save_upload = lambda user_id, file: None
library_log = logging.getLogger("flask-limiter")
library_log.addHandler(logging.NullHandler())
library_log.propagate = False


class Collector(logging.Handler):
    def __init__(self):
        super().__init__()
        self.messages = []

    def emit(self, record):
        self.messages.append(record.getMessage())


collector = Collector()
app.app.logger.handlers.clear()
app.app.logger.addHandler(collector)
app.app.logger.setLevel(logging.WARNING)
client = app.app.test_client()


def upload():
    return client.post(
        "/api/upload",
        data={"file": (io.BytesIO(b"payload"), "x.txt")},
        content_type="multipart/form-data",
    ).status_code


app.current_user = SimpleNamespace(id="user-1")
statuses = [upload() for _ in range(11)]
app.current_user = SimpleNamespace(id="user-2")
second_user = upload()
warning = (
    "Rate limit storage unreachable - "
    "falling back to in-memory storage"
)
warnings = collector.messages.count(warning)
expected = 1 if outage else 0
if statuses != [200] * 10 + [429] or second_user != 200:
    print(f"unexpected statuses: {statuses}, {second_user}")
    raise SystemExit(1)
print("user-1: ten 200, then 429; user-2: 200")
print(
    f"fallback warnings: {warnings}; expected: {expected}"
)
if warnings != expected:
    raise SystemExit(1)
