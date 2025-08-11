from schemas.proyecto_schema import ProyectoCreate
from models.proyectos import Proyectos


class ProyectosService:
    @staticmethod
    def create(data: ProyectoCreate):
        Proyectos.create(**data.dict())

    @staticmethod
    def list():
        return list(Proyectos.select())




