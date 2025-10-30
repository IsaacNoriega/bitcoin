"""Filtro de almacenamiento: guarda la transacción procesada en SQLite."""
import sqlite3
import os
from datetime import datetime, timezone

# permitir override para tests: PIPELINE_DATA_DIR
def _db_path():
    env = os.getenv("PIPELINE_DATA_DIR")
    if env:
        db_dir = env
    else:
        db_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", "data"))
    return os.path.join(db_dir, "transactions.db")

def _ensure_db(conn: sqlite3.Connection):
    cur = conn.cursor()
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id TEXT,
            btc_amount REAL,
            currency TEXT,
            amount_in_currency REAL,
            commission REAL,
            total REAL,
            created_at TEXT
        )
        """
    )
    conn.commit()

def store(ctx: dict) -> dict:
    # preparar datos
    user_id = ctx.get("user_id")
    btc_amount = float(ctx.get("btc_amount", 0))
    currency = ctx.get("currency")
    amount = float(ctx.get("amount_in_currency", 0))
    commission = float(ctx.get("commission_in_currency", 0))
    total = float(ctx.get("total", amount + commission))

    db_file = os.path.abspath(_db_path())
    os.makedirs(os.path.dirname(db_file), exist_ok=True)
    conn = sqlite3.connect(db_file)
    try:
        _ensure_db(conn)
        cur = conn.cursor()
        cur.execute(
            """
            INSERT INTO transactions (user_id, btc_amount, currency, amount_in_currency, commission, total, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (user_id, btc_amount, currency, amount, commission, total, datetime.now(timezone.utc).isoformat()),
        )
        conn.commit()
        out = dict(ctx)
        out["stored_id"] = cur.lastrowid
        return out
    finally:
        conn.close()
