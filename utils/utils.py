import uuid
import base64
import re
import os

def obtener_mac_address():
    """
    Retorna la MAC address física del equipo en formato string sin ':'
    """
    mac = uuid.getnode()
    mac_str = ':'.join(['{:02x}'.format((mac >> i) & 0xff) for i in reversed(range(0, 48, 8))])
    return mac_str.replace(":", "").lower()

def generar_id_unico():
    """
    Retorna un ID único con prefijo codificado de la MAC
    Formato: <mac_base64>-<uuid4>
    """
    mac = obtener_mac_address()
    mac_b64 = base64.urlsafe_b64encode(mac.encode()).decode().strip("=")
    uid = str(uuid.uuid4())
    return f"{mac_b64}-{uid}"
