from peewee import *
from .db import db
from utils.utils import generar_id_unico

class BaseModel(Model):
    class Meta:
        database = db


class terreno(BaseModel):
    id = CharField(primary_key=True, default=generar_id_unico)  # <- ID único personalizado
    proyecto_id = IntegerField(null=True)
    parcela = CharField(null=True)
    dc = IntegerField(null=True)
    manzana = CharField(null=True)
    solar = CharField(null=True)
    contrato = CharField(null=True)
    contribuyente = CharField(null=True)
    area = DecimalField(null=True, default=0.0)
    plan_titulacion = CharField(null=True)
    area_titulada = DecimalField(null=True, default=0.0)
    dif_area = DecimalField(null=True, default=0.0)
    matricula = CharField(null=True)

class propietario(BaseModel):
    terreno_id = CharField(null=True)
    doc_iden = CharField(null=True)
    tipo_doc_iden = CharField(null=True)
    estado_civil = CharField(null=True)
    correo = CharField(null=True)
    telefono = CharField(null=True)


class inquilino(BaseModel):
    terreno_id = CharField(null=True)
    estatus_ocupacion = CharField(null=True)
    ocupante = CharField(null=True)
    nacionalidad = CharField(null=True)
    cedula_inq = CharField(null=True)
    telefono_inq= CharField(null=True)
    indocumentado = BooleanField(null=True)

class construccion(BaseModel):
    terreno_id = CharField(null=True)
    tipo_const = CharField(null=True)
    tipo_uso = CharField(null=True)
    material = CharField(null=True)
    documentacion = BooleanField(null=True)
    tipo_documentacion = CharField(null=True)


class ventas_terreno(BaseModel):
    terreno_id = CharField(null=True)
    telefono = CharField(null=True)
    fecha = DateField(null=True)
    meses = CharField(null=True)
    area = DecimalField(null=True, default=0.0)
    cuota = DecimalField(null=True, default=0.0)
    total = DecimalField(null=True, default=0.0)
    pagado =DecimalField(null=True, default=0.0)
    mora = DecimalField(null=True, default=0.0)
    total_pagado = DecimalField(null=True, default=0.0)

