# Gestión de Tareas (Flask + Excel + SQL Server)

Aplicación web interna para que un equipo de atención al cliente de una comercializadora eléctrica registre cada gestión (contrato, tipo, asunto, tiempo invertido). Cada registro se guarda en Excel y, opcionalmente, en SQL Server.

Proyecto personal creado como herramienta interna. Los nombres de empresas y agentes de la interfaz son genéricos (`EMPRESA1..4`, `AGENTE 1..8`); edita `AplicacionGestionDeTareas/server/templates/index.html` para adaptarlos.

## Tecnologías
Python 3, Flask, pandas/openpyxl, pyodbc (SQL Server), jQuery, Select2, SweetAlert2. Servicio de Windows opcional con pywin32.

## Instalación
```powershell
cd AplicacionGestionDeTareas
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python server\main.py
```
Abre http://127.0.0.1:5000

## Configuración (variables de entorno, ver `.env.example`)
| Variable | Descripción | Por defecto |
|---|---|---|
| `EXPORT_LOCAL_DIR` | Carpeta de los Excel | `server/exports` |
| `EXPORT_NETWORK_DIR` | Copia en carpeta compartida (opcional) | desactivado |
| `DB_SERVER`, `DB_NAME` | Activan el guardado en SQL Server | desactivado |
| `DB_USER`, `DB_PASSWORD` | Si no se indican, se usa autenticación de Windows | |
| `DB_DRIVER` | Driver ODBC | `SQL Server` |
| `DB_TABLE` | Nombre de la tabla | `Tareas` |
| `APP_HOST`, `APP_PORT` | Dirección y puerto (usa `0.0.0.0` para abrirla a la red) | `127.0.0.1:5000` |

Usa un usuario de SQL con permisos solo de `INSERT` en la tabla, nunca `sa`.

## Tabla SQL de ejemplo
```sql
CREATE TABLE Tareas (
    Id INT IDENTITY PRIMARY KEY,
    Agente NVARCHAR(100), Fecha NVARCHAR(20), Inicio NVARCHAR(40), Fin NVARCHAR(40),
    TiempoTotal NVARCHAR(20), TiempoTicket NVARCHAR(20), Comercializadora NVARCHAR(100),
    NumeroContrato NVARCHAR(50), Tipo NVARCHAR(50), Asunto NVARCHAR(200), Observaciones NVARCHAR(MAX)
);
```

## Comportamiento
- `POST /guardar` valida los campos obligatorios (400 si faltan).
- Intenta guardar en cada destino por separado. Si alguno falla pero otro funciona, responde 200 con `warnings` y la web avisa al usuario. Si todos fallan, responde 500.

## Servicio de Windows (opcional)
Desde la carpeta `AplicacionGestionDeTareas`:

```powershell
python server\arrancar_servicio.py install
python server\arrancar_servicio.py start
```
