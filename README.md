# Pipeline de procesamiento de transacciones BTC

Proyecto de ejemplo que implementa un pipeline con 5 filtros para procesar una transacción de compra de Bitcoin (BTC).

Filtros implementados:
- Validación
- Autenticación (simulada con JSON)
- Transformación (conversión BTC -> moneda base, servicio simulado)
- Cálculo de comisiones (5.00 USD fijo convertido a la moneda base)
- Almacenamiento (SQLite)

Estructura:
- `src/pipeline/filters`: módulos de cada filtro
- `src/pipeline/services`: servicios simulados (usuarios, exchange)
- `data/users.json`: usuarios simulados
- `data/transactions.db`: base de datos SQLite (creada al ejecutar)
- `tests/`: tests de integración

Cómo ejecutar los tests (PowerShell):

```powershell
python -m pip install -r requirements.txt
python -m pytest -q
```

Ejemplo de uso (ejecutar runner):

```powershell
python -m src.pipeline.runner
```
