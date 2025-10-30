"""Filtro de cálculo de comisiones: comisión fija en USD convertida a la moneda base."""
from ..services.exchange import get_rate_for

COMMISSION_USD = 5.00

def apply_commission(ctx: dict) -> dict:
    currency = ctx.get("currency")
    if currency is None:
        raise ValueError("currency ausente en contexto")

    # convertir comisión USD -> currency aprovechando tasas (USD per BTC)
    # usamos la proporción currency_per_btc / usd_per_btc para convertir montos
    usd_rate = get_rate_for("USD")
    currency_rate = get_rate_for(currency)

    # 1 USD in currency = currency_rate / usd_rate (because both are X per BTC)
    usd_to_currency = currency_rate / usd_rate
    commission_in_currency = round(COMMISSION_USD * usd_to_currency, 8)

    out = dict(ctx)
    out["commission_in_currency"] = commission_in_currency
    out["commission_usd"] = COMMISSION_USD
    # total procesado = amount_in_currency + commission
    amount = out.get("amount_in_currency", 0)
    out["total"] = round(amount + commission_in_currency, 8)
    return out
