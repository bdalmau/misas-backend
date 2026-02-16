from fastapi import APIRouter, HTTPException, Depends, Request
from firestore_connection import db
from auth import hash_password
from middlewares import auth_required, role_required
from google.cloud import firestore

router = APIRouter()

@router.get("/usuarios")
async def listar_usuarios(
    request: Request,
    auth=Depends(auth_required),
    role=Depends(role_required("admin"))
):
    docs = db.collection("Usuarios").stream()
    usuarios = []

    for d in docs:
        data = d.to_dict()

        # ⭐ Ocultar superadmin
        if data.get("esSuperAdmin") is True:
            continue

        usuarios.append({**data, "id": d.id})

    return usuarios




@router.post("/usuarios")
async def crear_usuario(data: dict, request: Request,
                        auth=Depends(auth_required),
                        role=Depends(role_required("admin"))):

    if "usuario" not in data or "password" not in data or "rol" not in data:
        raise HTTPException(status_code=400, detail="Datos incompletos")

    data["passwordHash"] = hash_password(data["password"])
    del data["password"]

    data["activo"] = True
    data["fechaCreacion"] = firestore.SERVER_TIMESTAMP

    doc = db.collection("Usuarios").add(data)
    return {"id": doc[1].id}

@router.put("/usuarios/{id}")
async def editar_usuario(id: str, data: dict, request: Request,
                         auth=Depends(auth_required),
                         role=Depends(role_required("admin"))):

    if "password" in data:
        data["passwordHash"] = hash_password(data["password"])
        del data["password"]

    db.collection("Usuarios").document(id).update(data)
    return {"ok": True}

@router.delete("/usuarios/{id}")
async def borrar_usuario(id: str, request: Request,
                         auth=Depends(auth_required),
                         role=Depends(role_required("admin"))):

    db.collection("Usuarios").document(id).delete()
    return {"ok": True}