"""Orquestador del pipeline: aplica los filtros en orden."""
from .filters.validation import validate
from .filters.authentication import authenticate
from .filters.transform import transform
from .filters.commission import apply_commission
from .filters.storage import store

def run_transaction(transaction: dict) -> dict:
    """Ejecuta la transacción por los 5 filtros y devuelve el contexto final."""
    ctx = validate(transaction)
    ctx = authenticate(ctx)
    ctx = transform(ctx)
    ctx = apply_commission(ctx)
    ctx = store(ctx)
    return ctx

def main():
    # ejemplo de uso
    tx = {
        "user_id": "1",
        "btc_amount": 0.01,
        "currency": "USD",
    }
    result = run_transaction(tx)
    print("Transacción procesada:")
    for k, v in result.items():
        print(f"  {k}: {v}")

if __name__ == "__main__":
    main()
