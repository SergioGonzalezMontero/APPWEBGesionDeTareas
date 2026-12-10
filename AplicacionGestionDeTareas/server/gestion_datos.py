import logging
import os
import threading
from datetime import datetime

import pandas as pd

import config

logger = logging.getLogger(__name__)
_lock = threading.Lock()

COLUMNAS = [
    "Agente", "Fecha", "Inicio", "Fin", "TiempoTotal", "TiempoTicket",
    "Comercializadora", "NumeroContrato", "Tipo", "Asunto", "Observaciones",
]


def _fila(data):
    return {
        "Agente": data.get("Agente"),
        "Fecha": data.get("Fecha"),
        "Inicio": data.get("Inicio"),
        "Fin": data.get("Fin"),
        "TiempoTotal": data.get("TiempoTotal"),
        "TiempoTicket": data.get("TiempoTicket"),
        "Comercializadora": data.get("comercializadora"),
        "NumeroContrato": data.get("NumeroContrato"),
        "Tipo": data.get("Tipo"),
        "Asunto": data.get("TicketAsunto"),
        "Observaciones": data.get("Observaciones"),
    }


def _anadir_a_excel(ruta, fila):
    nueva = pd.DataFrame([fila], columns=COLUMNAS)
    if os.path.exists(ruta):
        nueva = pd.concat([pd.read_excel(ruta, dtype=str), nueva.astype(str)], ignore_index=True)
    nueva.to_excel(ruta, index=False)


def _guardar_en(carpeta, nombre, data):
    os.makedirs(carpeta, exist_ok=True)
    ruta = os.path.join(carpeta, nombre)
    with _lock:
        _anadir_a_excel(ruta, _fila(data))
    logger.info("Registro guardado en %s", ruta)


def guardar_excel_local(data):
    nombre = f"Gestion de Tareas {datetime.now():%d-%m-%Y}.xlsx"
    _guardar_en(config.EXPORT_LOCAL_DIR, nombre, data)


def guardar_excel_red(data):
    """Copia en carpeta compartida. No hace nada si EXPORT_NETWORK_DIR está vacío."""
    if not config.EXPORT_NETWORK_DIR:
        return
    nombre = f"Gestion de Tareas {datetime.now():%d-%m-%Y}.xlsx"
    _guardar_en(config.EXPORT_NETWORK_DIR, nombre, data)
