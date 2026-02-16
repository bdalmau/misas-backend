from fastapi import APIRouter, HTTPException, Depends, Request
from firestore_connection import db
from models.ficha_misa import FichaMisa
from typing import Dict, Any
from middlewares import auth_required, role_required
from google.cloud import firestore

router = APIRouter(prefix="/fichas", tags=["Fichas de Misa"])

COLLECTION = "FichaMisa"


# ---------------------------------------------------------
# GET: Listar todas las fichas
# (si quieres protegerlo, descomenta auth=Depends(auth_required))
# ---------------------------------------------------------
@router.get("")
@router.get("/")
def listar_fichas():
    docs = db.collection(COLLECTION).stream()
    fichas = []

    for doc in docs:
        data = doc.to_dict()
        data["MisaID"] = doc.id
        fichas.append(data)

    return {"fichas": fichas}


# ---------------------------------------------------------
# GET: Obtener ficha por ID
# ---------------------------------------------------------
@router.get("/{ficha_id}")
def obtener_ficha(ficha_id: str):
    doc = db.collection(COLLECTION).document(ficha_id).get()

    if not doc.exists:
        raise HTTPException(status_code=404, detail="Ficha no encontrada")

    data = doc.to_dict()
    data["MisaID"] = doc.id

    return {"ficha": data}


# ---------------------------------------------------------
# POST: Crear nueva ficha (requiere login)
# ---------------------------------------------------------
@router.post("")
@router.post("/")
async def crear_ficha(
    ficha: FichaMisa,
    request: Request,
    auth=Depends(auth_required),
    role=Depends(role_required("admin", "editor"))

):
    data = {k: v for k, v in ficha.dict().items() if v is not None}

    # Auditoría
    data["CreadoPor"] = request.state.userID
    data["ModificadoPor"] = request.state.userID
    data["FechaCreacion"] = firestore.SERVER_TIMESTAMP
    data["FechaModificacion"] = firestore.SERVER_TIMESTAMP

    doc_ref = db.collection(COLLECTION).add(data)
    new_id = doc_ref[1].id

    return {"id": new_id, "mensaje": "Ficha creada correctamente"}


# ---------------------------------------------------------
# PUT: Actualización parcial (requiere login)
# ---------------------------------------------------------
@router.put("/{ficha_id}")
async def actualizar_ficha(
    ficha_id: str,
    ficha: FichaMisa,
    request: Request,
    auth=Depends(auth_required),
    role=Depends(role_required("admin", "editor"))
):
    doc_ref = db.collection(COLLECTION).document(ficha_id)

    if not doc_ref.get().exists:
        raise HTTPException(status_code=404, detail="Ficha no encontrada")

    update_data: Dict[str, Any] = {
        k: v for k, v in ficha.dict().items() if v is not None
    }

    if not update_data:
        raise HTTPException(status_code=400, detail="No hay campos para actualizar")

    # Auditoría
    update_data["ModificadoPor"] = request.state.userID
    update_data["FechaModificacion"] = firestore.SERVER_TIMESTAMP

    doc_ref.update(update_data)

    return {"id": ficha_id, "mensaje": "Ficha actualizada correctamente"}


# ---------------------------------------------------------
# DELETE: Eliminar ficha (solo admin)
# ---------------------------------------------------------
@router.delete("/{ficha_id}")
async def eliminar_ficha(
    ficha_id: str,
    request: Request,
    auth=Depends(auth_required),
    role=Depends(role_required("admin"))
):
    doc_ref = db.collection(COLLECTION).document(ficha_id)

    if not doc_ref.get().exists:
        raise HTTPException(status_code=404, detail="Ficha no encontrada")

    doc_ref.delete()

    return {"id": ficha_id, "mensaje": "Ficha eliminada correctamente"}