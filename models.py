from pydantic import BaseModel
from typing import Optional

class Precio(BaseModel):
    producto: str
    precio: int
    fecha: str

class Tienda(BaseModel):
    codigo: str
    nombre: str
    tipo: str

class Estacion(BaseModel):
    id: str
    compania: str
    direccion: str
    comuna: str
    region: str
    latitud: float
    longitud: float
    distancia: float
    precios: list[Precio]
    tienda: Optional[Tienda] = None
    tiene_tienda: bool