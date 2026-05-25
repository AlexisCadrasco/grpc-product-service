from dataclasses import dataclass
from typing import Optional

@dataclass
class Product:
    id: Optional[int]
    nombre: str
    descripcion: str
    precio: float
