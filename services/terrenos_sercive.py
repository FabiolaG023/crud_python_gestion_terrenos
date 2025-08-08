
from schemas.terreno_schema import TerrenoCreate
from models.terrenos import terreno

class terrenosService:
    @staticmethod
    def create(terreno_data: TerrenoCreate):
        terreno.create(**terreno_data.dict())

    @staticmethod
    def list():
        return list(terreno.select())