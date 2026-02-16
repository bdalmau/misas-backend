from fastapi import APIRouter, HTTPException, Request
from firestore_connection import db
from auth import verificar_password, crear_token

router = APIRouter()

@router.post("/login")
def login(data: dict):
    usuario = data.get("usuario")
    password = data.get("password")

    if not usuario or not password:
        raise HTTPException(status_code=400, detail="Faltan datos")

    query = db.collection("Usuarios").where("usuario", "==", usuario).limit(1).get()
    if not query:
        raise HTTPException(status_code=401, detail="Usuario o contraseña incorrectos")

    user_doc = query[0]
    user = user_doc.to_dict()

    if not verificar_password(password, user["passwordHash"]):
        raise HTTPException(status_code=401, detail="Usuario o contraseña incorrectos")

    token = crear_token({
        "userID": user_doc.id,
        "rol": user["rol"]
    })

    return {
        "token": token,
        "userID": user_doc.id,
        "rol": user["rol"],
        "usuario": user["usuario"]
    }

@router.get("/me")
def me(request: Request):
    return request.state.user