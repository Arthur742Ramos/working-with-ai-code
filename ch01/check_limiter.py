import io, logging, os, sys
from types import SimpleNamespace

mode = sys.argv[1] if len(sys.argv) == 2 else ""
if mode not in ("outage", "healthy"):
    raise SystemExit("Choose outage or healthy")

outage = mode == "outage"
os.environ["REDIS_URL"] = (
    "redis://127.0.0.1:1/0" if outage else "memory://"
)
import app  # Set REDIS_URL before importing app.

app.app.config.update(LOGIN_DISABLED=True, TESTING=False)
app.save_upload = lambda user_id, file: None
lib_log = logging.getLogger("flask-limiter")
lib_log.addHandler(logging.NullHandler())
lib_log.propagate = False

seen = []
handler = logging.Handler()
handler.emit = lambda r: seen.append(r.getMessage())
app.app.logger.handlers = [handler]
app.app.logger.setLevel(logging.WARNING)
client = app.app.test_client()


def post():
    data = {"file": (io.BytesIO(b"x"), "x.txt")}
    return client.post("/api/upload", data=data).status_code


app.current_user = SimpleNamespace(id="user-1")
statuses = [post() for _ in range(11)]
app.current_user = SimpleNamespace(id="user-2")
second = post()
msg = (
    "Rate limit storage unreachable - "
    "falling back to in-memory storage"
)
warnings, expected = seen.count(msg), int(outage)
assert statuses == [200] * 10 + [429] and second == 200
print("user-1: ten 200, then 429; user-2: 200")
print(f"warnings: {warnings}; expected: {expected}")
raise SystemExit(0 if warnings == expected else 1)
