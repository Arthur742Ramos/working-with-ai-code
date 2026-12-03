"""Run the focused, broader, or logging incident check."""
import sys
import orders


def focused(db):
    rows = db.execute("""
        SELECT i.code, i.qty FROM items i
        LEFT JOIN products p ON p.code = i.code
        WHERE i.order_id = 7 AND p.code IS NULL
    """).fetchall()
    assert [tuple(row) for row in rows] == [(90233, 2)]
    print("SEED: order=7 code=90233 qty=2")
    try:
        orders.build_summary(db, 7)
    except Exception as exc:
        expected = getattr(
            orders, "MissingProductError", ()
        )
        message = "order 7 references missing product 90233"
        if (
            isinstance(exc, expected)
            and str(exc) == message
        ):
            print(f"PASS: {type(exc).__name__}: {exc}")
            return 0
        print(f"FAIL: {type(exc).__name__}: {exc}")
        return 1
    print("FAIL: missing product was accepted")
    return 1


def broader(db):
    service = orders.Service(db)
    assert service.handle(1) == (
        200, {"order": 1, "total_cents": 2498}
    )
    message = "order 7 references missing product 90233"
    expected = (422, {"error": message})
    assert service.handle(7) == expected
    assert service.handle(7) == expected
    assert 7 not in service.cache
    assert service.handle(99) == (
        404, {"error": "no such order"}
    )
    print("PASS: valid order, orphan, cache, and 404")
    return 0


def logging_check(db):
    service = orders.Service(db)
    status, _ = service.handle(7)
    expected = (
        "ERROR order=7 422 "
        "order 7 references missing product 90233"
    )
    if status != 422 or service.logs != [expected]:
        print(f"FAIL: status={status} logs={service.logs}")
        return 1
    print(f"PASS: {service.logs[0]}")
    return 0


def plan(db):
    count = db.execute(
        "SELECT count(*) FROM items WHERE order_id = 120"
    ).fetchone()[0]
    indexes = db.execute(
        "SELECT count(*) FROM pragma_index_list('products')"
    ).fetchone()[0]
    detail = db.execute(
        "EXPLAIN QUERY PLAN SELECT price FROM products "
        "WHERE code = 26176"
    ).fetchone()[3]
    print(f"items={count} indexes={indexes} plan={detail}")
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in (
        "focused", "broader", "logging", "plan"
    ):
        raise SystemExit(
            "choose focused, broader, logging, or plan"
        )
    db = orders.seed()
    checks = {
        "focused": focused,
        "broader": broader,
        "logging": logging_check,
        "plan": plan,
    }
    raise SystemExit(checks[sys.argv[1]](db))
