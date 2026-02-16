from fastapi import Request, HTTPException
from fastapi.security import HTTPBearer
from auth import verificar_token
from firestore_connection import db

security = HTTPBearer()

async def auth_required(request: Request):
    token = request.headers.get("Authorization")
    if not token:
        raise HTTPException(status_code=401, detail="Token requerido")

    token = token.replace("Bearer ", "")
    payload = verificar_token(token)
    if not payload:
        raise HTTPException(status_code=401, detail="Token inválido")

    user_ref = db.collection("Usuarios").document(payload["userID"]).get()
    if not user_ref.exists:
        raise HTTPException(status_code=401, detail="Usuario no encontrado")

    user = user_ref.to_dict()
    if not user.get("activo", True):
        raise HTTPException(status_code=403, detail="Usuario inactivo")

    request.state.user = user
    request.state.userID = payload["userID"]
    return True

def role_required(*roles):
    async def wrapper(request: Request):
        user = request.state.user
        if user["rol"] not in roles:
            raise HTTPException(status_code=403, detail="No tienes permisos")
        return True
    return wrapper