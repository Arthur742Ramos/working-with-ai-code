import hashlib
import json
from pathlib import Path

plan = Path("plan.txt").read_bytes()
approval = {
    "approver": "release-owner",
    "target": "production/sample-api",
    "plan_digest": (
        "sha256:" + hashlib.sha256(plan).hexdigest()
    ),
    "expires_at": "2030-04-25T10:00:00+00:00",
}
Path("approval.json").write_text(
    json.dumps(approval) + "\n", encoding="utf-8"
)
