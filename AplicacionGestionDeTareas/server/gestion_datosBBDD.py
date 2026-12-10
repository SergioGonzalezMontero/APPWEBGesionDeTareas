import logging

import config

try:
    import pyodbc
except ImportError:  # permite arrancar la app sin driver si no se usa la BBDD
    pyodbc = None

logger = logging.getLogger(__name__)

# Orden de columnas de la tabla -> clave del JSON que envía el navegador.
# Se construye por nombre para que el valor nunca acabe en la columna equivocada.
COLUMNAS = [
    ("Agente", "Agente"),
    ("Fecha", "Fecha"),
    ("Inicio", "Inicio"),
    ("Fin", "Fin"),
    ("TiempoTotal", "TiempoTotal"),
    ("TiempoTicket", "TiempoTicket"),
    ("Comercializadora", "comercializadora"),
    ("NumeroContrato", "NumeroContrato"),
    ("Tipo", "Tipo"),
    ("Asunto", "TicketAsunto"),
    ("Observaciones", "Observaciones"),
]


def _odbc(valor):
    """Escapa un valor para la cadena de conexión ODBC: {valor} con } duplicado."""
    return "{" + str(valor).replace("}", "}}") + "}"


def _cadena_conexion():
    partes = [
        "DRIVER=" + _odbc(config.DB_DRIVER),
        "SERVER=" + _odbc(config.DB_SERVER),
        "DATABASE=" + _odbc(config.DB_NAME),
    ]
    if config.DB_USER:
        partes.append("UID=" + _odbc(config.DB_USER))
        partes.append("PWD=" + _odbc(config.DB_PASSWORD))
    else:
        partes.append("Trusted_Connection=yes")
    return ";".join(partes) + ";"


def construir_insert(data):
    """Devuelve (sql, parametros) con las columnas y los valores en el mismo orden."""
    nombres = [col for col, _ in COLUMNAS]
    valores = [data.get(clave) for _, clave in COLUMNAS]
    marcas = ", ".join("?" for _ in nombres)
    sql = f"INSERT INTO {config.DB_TABLE} ({', '.join(nombres)}) VALUES ({marcas})"
    return sql, valores


def guardarBBDD(data):
    """Inserta el registro en SQL Server. Lanza excepción si falla."""
    if pyodbc is None:
        raise RuntimeError("pyodbc no está instalado")
    sql, valores = construir_insert(data)
    with pyodbc.connect(_cadena_conexion(), timeout=config.DB_TIMEOUT) as conn:
        with conn.cursor() as cursor:
            cursor.execute(sql, *valores)
        conn.commit()
    logger.info("Registro guardado en SQL Server")
