"""Servicio simulado de usuarios. Usa un JSON local en data/users.json."""
import json
import os

def _load_users():
    # Permitir override con variable de entorno para tests
    env = os.getenv("PIPELINE_DATA_DIR")
    if env:
        path = os.path.abspath(os.path.join(env, "users.json"))
    else:
        # por defecto, buscar data/ en la raíz del repo (tres niveles desde services)
        path = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", "data", "users.json"))

    if not os.path.exists(path):
        return {}
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def get_user_by_id(user_id: str):
    users = _load_users()
    return users.get(str(user_id))
