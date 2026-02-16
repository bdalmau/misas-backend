from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class UsuarioModel(BaseModel):
    nombre: str
    email: str
    rol: str = "usuario"   # admin / usuario
    activo: bool = True
    notas: Optional[str] = None
    fecha_creacion: Optional[datetime] = None
    esSuperAdmin: Optional[bool] = False   # ⭐ nuevo campo