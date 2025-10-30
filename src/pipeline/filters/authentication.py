"""Filtro de autenticación: verifica que el user_id exista en la 'DB' simulada."""
from ..services.users_db import get_user_by_id

def authenticate(ctx: dict) -> dict:
    user_id = ctx.get("user_id")
    if not user_id:
        raise ValueError("No user_id en contexto")

    user = get_user_by_id(user_id)
    if user is None:
        raise PermissionError(f"Usuario no encontrado: {user_id}")

    # anexar información del usuario al contexto
    ctx = dict(ctx)
    ctx["user"] = user
    return ctx
