"""Filtro de validación: comprueba campos obligatorios en la transacción."""

REQUIRED_CURRENCIES = {"USD", "EUR", "GBP"}

def validate(transaction: dict) -> dict:
    """Valida la transacción y devuelve el contexto (posible raise de ValueError).

    transaction espera claves: user_id, btc_amount, currency
    """
    if not isinstance(transaction, dict):
        raise ValueError("Transacción debe ser un dict")

    missing = [k for k in ("user_id", "btc_amount", "currency") if k not in transaction]
    if missing:
        raise ValueError(f"Faltan campos obligatorios: {', '.join(missing)}")

    if transaction["currency"] not in REQUIRED_CURRENCIES:
        raise ValueError(f"Moneda inválida: {transaction['currency']}")

    # tipo y rango
    try:
        btc = float(transaction["btc_amount"])
    except Exception:
        raise ValueError("btc_amount debe ser numérico")

    if btc <= 0:
        raise ValueError("btc_amount debe ser mayor que 0")

    # devolver contexto con valores normalizados
    ctx = dict(transaction)
    ctx["btc_amount"] = btc
    return ctx
