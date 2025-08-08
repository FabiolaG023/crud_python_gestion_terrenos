from peewee import *
from .db import db
from utils.utils import generar_id_unico

class BaseModel(Model):
    class Meta:
        database = db


class terreno(BaseModel):
    id = CharField(primary_key=True, default=generar_id_unico)  # <- ID único personalizado
    parcela = CharField()
    dc = IntegerField()
    manzana = CharField()
    solar = CharField()
    contrato = CharField()
    contribuyente = CharField()
    area = DecimalField()
    plan_titulacion = CharField()
    area_titulada = DecimalField()
    dif_area = DecimalField()
    matricula = CharField()

class propietario(BaseModel):
    terreno_id = CharField()
    doc_iden = CharField()
    tipo_doc_iden = CharField()
    estado_civil = CharField()
    correo = CharField()
    telefono = CharField()


class inquilino(BaseModel):
    terreno_id = CharField()
    estatus_ocupacion = CharField()
    ocupante = CharField()
    nacionalidad = CharField()
    cedula_inq = CharField()
    telefono_inq= CharField()
    indocumentado = BooleanField()

class construccion(BaseModel):
    terreno_id = CharField()
    tipo_const = CharField()
    tipo_uso = CharField()
    material = CharField()
    documentacion = BooleanField()
    tipo_documentacion = CharField()


class ventas_terreno(BaseModel):
    terreno_id = CharField()
    telefono = CharField()
    fecha = DateField()
    meses = CharField()
    area = DecimalField()
    cuota = DecimalField()
    total = DecimalField()
    pagado =DecimalField()
    mora = DecimalField()
    total_pagado = DecimalField()

