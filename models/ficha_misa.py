from pydantic import BaseModel
from typing import Optional

class FichaMisa(BaseModel):
    FechaSolicitud: Optional[str] = None
    Intenciones: Optional[str] = None
    NumeroMisas: Optional[int] = None
    Donativo: Optional[float] = None
    PagoRealizado: Optional[bool] = None
    FechaFija: Optional[str] = None
    FechaCelebracion: Optional[str] = None
    Observaciones: Optional[str] = None
    Celebrante: Optional[str] = None
    MisaAprobada: Optional[bool] = None
    Contacto: Optional[str] = None
    Email: Optional[str] = None
    Telefono: Optional[str] = None
    OtrosComentarios: Optional[str] = None
    MisaImpresa: Optional[bool] = None
    TipoMisa: Optional[str] = None