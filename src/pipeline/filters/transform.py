"""Filtro de transformación: convierte BTC a la moneda base usando servicio simulado."""
from ..services.exchange import get_rate_for

def transform(ctx: dict) -> dict:
    btc = ctx.get("btc_amount")
    currency = ctx.get("currency")
    if btc is None or currency is None:
        raise ValueError("Contexto debe contener btc_amount y currency")

    # obtener tasa: devuelve cantidad de moneda por 1 BTC (e.g., USD per BTC)
    rate = get_rate_for(currency)
    amount = btc * rate

    out = dict(ctx)
    out["rate"] = rate
    out["amount_in_currency"] = round(amount, 8)
    return out
