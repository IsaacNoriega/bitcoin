import os
import sqlite3
import pytest

from src.pipeline.filters.validation import validate
from src.pipeline.filters.authentication import authenticate
from src.pipeline.filters.transform import transform
from src.pipeline.filters.commission import apply_commission
from src.pipeline.filters.storage import store


def test_full_pipeline_creates_row(tmp_path, monkeypatch):
    # usar DB temporal en data dentro de tmp_path
    base = tmp_path / "workspace"
    base.mkdir()
    data_dir = base / "data"
    data_dir.mkdir()

    users_file = data_dir / "users.json"
    users_file.write_text('{"10": {"id": "10", "name": "TestUser"}}')

    # indicar al pipeline que use este data dir
    monkeypatch.setenv("PIPELINE_DATA_DIR", str(data_dir))

    tx = {"user_id": "10", "btc_amount": 0.02, "currency": "EUR"}

    # ejecutar filtros paso a paso y hacer prints para visibilidad
    ctx = validate(tx)
    print("Validation passed: required fields are present and btc_amount is valid")

    ctx = authenticate(ctx)
    print(f"Authentication passed: user found -> {ctx.get('user')}")

    ctx = transform(ctx)
    print(f"Transform passed: rate={ctx.get('rate')}, amount_in_currency={ctx.get('amount_in_currency')}")

    ctx = apply_commission(ctx)
    print(f"Commission passed: commission_in_currency={ctx.get('commission_in_currency')}, total={ctx.get('total')}")

    result = store(ctx)
    print(f"Storage passed: stored_id={result.get('stored_id')}")

    # comprobar que se agregó stored_id y que total >= amount
    assert "stored_id" in result
    assert result["total"] >= result["amount_in_currency"]

    # verificar DB
    db_path = data_dir / "transactions.db"
    assert db_path.exists()
    conn = sqlite3.connect(str(db_path))
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) FROM transactions")
    count = cur.fetchone()[0]
    conn.close()
    assert count >= 1
