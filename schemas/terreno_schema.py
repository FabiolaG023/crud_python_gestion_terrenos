from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel

class TerrenoCreate(BaseModel):
    proyecto_id: int | None = None
    parcela: int | None = None
    dc: int | None = None
    manzana: str | None = None
    solar: int | None = None
    contrato: str | None = None
    contribuyente: str | None = None
    area: Decimal | None = None
    plan_titulacion: str | None = None
    area_titulada: Decimal | None = None
    dif_area: Decimal | None = None
    matricula: str | None = None


class propietario(BaseModel):
    terreno_id : str | None = None
    doc_iden : str | None = None
    tipo_doc_iden: str | None = None
    estado_civil : str| None = None
    correo : str | None = None
    telefono : str | None = None

class inquilino(BaseModel):
    terreno_id : str | None = None
    estatus_ocupacion : str | None = None
    ocupante : str | None = None
    nacionalidad : str | None = None
    cedula_inq : str | None = None
    telefono_inq : str | None = None
    indocumentado : bool | None = None

class construccion(BaseModel):
    terreno_id : str | None = None
    tipo_const : str| None = None
    tipo_uso : str| None = None
    material : str| None = None
    documentacion : bool| None = None
    tipo_documentacion : str| None = None

class ventas_terreno(BaseModel):
    terreno_id : str | None = None
    telefono: str| None = None
    fecha : datetime| None = None
    meses : str| None = None
    area : Decimal| None = None
    cuota : Decimal| None = None
    total : Decimal| None = None
    pagado : Decimal| None = None
    mora  : Decimal| None = None
    total_pagado : Decimal| None = None