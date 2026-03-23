from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from firestore_connection import db
from routers.ficha_misa import router as fichas_router
from routes_auth import router as auth_router
from routes_usuarios import router as usuarios_router


app = FastAPI()

app.include_router(auth_router)
app.include_router(usuarios_router)


# ---------------------------------------------------------
# CORS (necesario para el frontend)
# ---------------------------------------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------------------------------------------------------
# Rutas principales
# ---------------------------------------------------------
@app.get("/")
def root():
    return {"status": "Backend funcionando correctamente"}

@app.get("/test-firestore")
def test_firestore():
    doc_ref = db.collection("Usuarios").document("test")
    doc_ref.set({"mensaje": "Firestore conectado"})
    return {"ok": True, "mensaje": "Documento creado en Firestore"}


# ---------------------------------------------------------
# Endpoint para mantener el backend despierto
# ---------------------------------------------------------
@app.get("/ping")
def ping():
    return {"status": "ok"}

# ---------------------------------------------------------
# Registrar router de fichas
# ---------------------------------------------------------
app.include_router(fichas_router)