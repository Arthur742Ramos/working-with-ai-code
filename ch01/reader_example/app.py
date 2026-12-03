import os

from flask import Flask, request
from flask_limiter import Limiter
from flask_login import (
    LoginManager,
    current_user,
    login_required,
)

app = Flask(__name__)
login_manager = LoginManager(app)


def save_upload(user_id, f):
    os.makedirs("uploads", exist_ok=True)
    f.save(os.path.join("uploads", str(user_id)))


def user_key():
    return str(current_user.id)


def on_limiter_fallback():
    app.logger.warning(
        "rate limiter entered in-memory fallback"
    )


limiter = Limiter(
    key_func=user_key,
    app=app,
    storage_uri=os.environ.get(
        "REDIS_URL",
        "memory://",
    ),
    in_memory_fallback_enabled=True,
)
limiter.logger = app.logger


@app.route("/api/upload", methods=["POST"])
@login_required
@limiter.limit("10 per minute")
def upload():
    f = request.files["file"]
    save_upload(current_user.id, f)
    return {"ok": True}
