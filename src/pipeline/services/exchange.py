"""Servicio simulado de exchange. En la realidad aquí habría una llamada HTTP a una API.

get_rate_for(currency) devuelve cantidad de moneda por 1 BTC (por ejemplo, USD per BTC)
"""
_RATES = {
    "USD": 30000.0,  # 1 BTC = 30000 USD
    "EUR": 27000.0,  # 1 BTC = 27000 EUR
    "GBP": 24000.0,  # 1 BTC = 24000 GBP
}

def get_rate_for(currency: str) -> float:
    currency = currency.upper()
    if currency not in _RATES:
        raise ValueError(f"No hay tasa para {currency}")
    return float(_RATES[currency])
