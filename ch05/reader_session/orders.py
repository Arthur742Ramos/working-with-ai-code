"""Small order-summary service for the incident."""
import sqlite3


class MissingProductError(Exception):
    pass


def seed():
    db = sqlite3.connect(":memory:")
    db.row_factory = sqlite3.Row
    db.executescript("""
        CREATE TABLE orders (id INTEGER);
        CREATE TABLE products (code INTEGER, price INTEGER);
        CREATE TABLE items (order_id INTEGER, code INTEGER,
                            qty INTEGER);
        INSERT INTO orders VALUES (1), (7), (120);
        INSERT INTO items VALUES (1, 101, 2);
        INSERT INTO items VALUES (7, 90233, 2);
    """)
    db.executemany(
        "INSERT INTO products VALUES (?, ?)",
        ((code, 1249) for code in range(1, 40001)),
    )
    db.executemany(
        "INSERT INTO items VALUES (?, ?, ?)",
        ((120, code, 1) for code in range(26176, 26242)),
    )
    return db


def build_summary(db, order_id):
    order = db.execute(
        "SELECT id FROM orders WHERE id = ?", (order_id,)
    ).fetchone()
    if order is None:
        return None
    items = db.execute(
        "SELECT code, qty FROM items WHERE order_id = ?",
        (order_id,),
    ).fetchall()
    total = 0
    for item in items:
        product = db.execute(
            "SELECT price FROM products WHERE code = ?",
            (item["code"],),
        ).fetchone()
        if product is None:
            raise MissingProductError(
                f"order {order_id} references "
                f"missing product {item['code']}"
            )
        total += product["price"] * item["qty"]
    return {"order": order_id, "total_cents": total}


class Service:
    def __init__(self, db):
        self.db = db
        self.cache = {}
        self.logs = []

    def handle(self, order_id):
        try:
            if order_id not in self.cache:
                result = build_summary(self.db, order_id)
                if result is None:
                    return 404, {"error": "no such order"}
                self.cache[order_id] = result
            return 200, self.cache[order_id]
        except MissingProductError as exc:
            self.logs.append(
                f"ERROR order={order_id} 422 {exc}"
            )
            return 422, {"error": str(exc)}
        except Exception:
            self.logs.append(f"ERROR order={order_id} 500")
            return 500, {"error": "internal error"}
