from enum import unique

from peewee import *
from .db import db

class BaseModel(Model):
    class Meta:
        database = db

class Proyectos(BaseModel):
    id = IntegerField(unique=True)  # <- ID único personalizado
    codigo = CharField(unique=True, null=True)
    nombre = CharField(unique=True, null=True)
    activo =IntegerField(default=1, null=True)
