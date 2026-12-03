import sqlite3


class MissingProductError(Exception):
    pass


db = sqlite3.connect(":memory:")
db.executescript("""
    CREATE TABLE products (code INTEGER, price INTEGER);
    CREATE TABLE items (order_id INTEGER, code INTEGER,
                        qty INTEGER);
    INSERT INTO products VALUES (101, 1249);
    INSERT INTO items VALUES (1, 101, 2);
    INSERT INTO items VALUES (7, 90233, 2);
""")


def summary(order_id):
    items = db.execute(
        "SELECT code, qty FROM items WHERE order_id = ?",
        (order_id,),
    ).fetchall()
    total = 0
    for code, qty in items:
        product = db.execute(
            "SELECT price FROM products WHERE code = ?",
            (code,),
        ).fetchone()
        price = product[0]
        total += price * qty
    return total


missing = db.execute("""
    SELECT i.code, i.qty FROM items i
    LEFT JOIN products p ON i.code = p.code
    WHERE i.order_id = 7 AND p.code IS NULL
""").fetchall()
assert missing == [(90233, 2)]
assert summary(1) == 2498  # cents
print("PASS: orphan found; valid total is 2498 cents")

try:
    summary(7)
except MissingProductError as exc:
    assert str(exc) == (
        "order 7 references missing product 90233"
    )
    print(f"PASS: {exc}")
except Exception as exc:
    print(f"FAIL: {type(exc).__name__}: {exc}")
    raise SystemExit(1)
else:
    raise AssertionError("missing product was accepted")
