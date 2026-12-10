"""Configuración de la aplicación. Todo se lee de variables de entorno (ver .env.example)."""
import os
import re

BASE_DIR = os.path.abspath(os.path.dirname(__file__))


def _env(nombre, defecto=""):
    return os.environ.get(nombre, defecto)


# --- Base de datos (SQL Server, opcional) ---
DB_DRIVER = _env("DB_DRIVER", "SQL Server")
DB_SERVER = _env("DB_SERVER")
DB_NAME = _env("DB_NAME")
DB_USER = _env("DB_USER")
DB_PASSWORD = _env("DB_PASSWORD")
DB_TABLE = _env("DB_TABLE", "Tareas")
DB_TIMEOUT = int(_env("DB_TIMEOUT", "5"))

if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]{0,63}", DB_TABLE):
    raise ValueError("DB_TABLE solo puede contener letras, números y guion bajo")

# Solo se usa la BBDD si se indican servidor y nombre de base de datos.
DB_ENABLED = bool(DB_SERVER and DB_NAME)

# --- Exportación a Excel ---
EXPORT_LOCAL_DIR = _env("EXPORT_LOCAL_DIR", os.path.join(BASE_DIR, "exports"))
# Carpeta compartida de red (opcional). Vacío = desactivado.
EXPORT_NETWORK_DIR = _env("EXPORT_NETWORK_DIR")

# --- Servidor ---
APP_HOST = _env("APP_HOST", "127.0.0.1")
APP_PORT = int(_env("APP_PORT", "5000"))
FLASK_DEBUG = _env("FLASK_DEBUG", "0") == "1"
LOG_FILE = _env("LOG_FILE", os.path.join(BASE_DIR, "servicio.log"))
