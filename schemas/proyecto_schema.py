from pydantic import BaseModel


class ProyectoCreate(BaseModel):
    codigo: str | None = None
    nombre: str | None = None
    activo: int