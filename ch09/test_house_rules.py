"""Reject listed transports in feature modules."""

import ast
from dataclasses import dataclass
from pathlib import Path

HERE = Path(__file__).parent

ALLOWED_MODULES = {"http_client.py"}
UNAPPROVED_HTTP_MODULES = {
    "aiohttp",
    "http",
    "httpx",
    "requests",
    "socket",
    "urllib",
}


@dataclass(frozen=True)
class Violation:
    path: Path
    line: int
    module: str

    def display(self, root: Path) -> str:
        path = self.path.relative_to(root)
        return (
            f"{path}:{self.line}: "
            "unapproved outbound HTTP import: "
            f"{self.module}"
        )


def feature_modules(root: Path):
    for path in sorted(root.glob("*.py")):
        if (path.name.startswith("test_")
                or path.name in ALLOWED_MODULES):
            continue
        yield path


def imported_modules(tree: ast.AST):
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                yield node.lineno, alias.name
        elif (isinstance(node, ast.ImportFrom)
              and node.module):
            yield node.lineno, node.module


def find_unapproved_http_imports(root: Path):
    violations = []
    for path in feature_modules(root):
        tree = ast.parse(
            path.read_text(encoding="utf-8"),
            filename=str(path),
        )
        for line, module in imported_modules(tree):
            root_module = module.split(".", 1)[0]
            if root_module in UNAPPROVED_HTTP_MODULES:
                violations.append(
                    Violation(path, line, module)
                )
    return violations


def test_no_unapproved_http_clients():
    violations = find_unapproved_http_imports(HERE)
    details = "\n".join(
        violation.display(HERE) for violation in violations
    )
    assert not violations, (
        "outbound HTTP must go through http_client.call; "
        f"found direct transport imports:\n{details}"
    )


def test_direct_requests_source_proves_guard_is_live(
    tmp_path,
):
    source = tmp_path / "alerts.py"
    source.write_text(
        "import requests\n", encoding="utf-8"
    )

    violations = find_unapproved_http_imports(tmp_path)

    messages = [item.display(tmp_path) for item in violations]
    assert messages == [
        "alerts.py:1: unapproved outbound HTTP import: "
        "requests"
    ]
