import logging
import os

from flask import Flask, jsonify, render_template, request

import config
from gestion_datos import guardar_excel_local, guardar_excel_red
from gestion_datosBBDD import guardarBBDD

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    handlers=[logging.FileHandler(config.LOG_FILE, encoding="utf-8"), logging.StreamHandler()],
)
logger = logging.getLogger(__name__)

app = Flask(
    __name__,
    template_folder=os.path.join(config.BASE_DIR, "templates"),
    static_folder=os.path.join(config.BASE_DIR, "static"),
)

CAMPOS_OBLIGATORIOS = ["Agente", "NumeroContrato", "comercializadora", "TicketAsunto", "Tipo", "TiempoTicket"]


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/guardar", methods=["POST"])
def guardar_route():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "El cuerpo debe ser un JSON válido"}), 400

    faltan = [c for c in CAMPOS_OBLIGATORIOS if not str(data.get(c, "")).strip()]
    if faltan:
        return jsonify({"error": "Faltan campos obligatorios: " + ", ".join(faltan)}), 400

    destinos = [("Excel local", guardar_excel_local), ("Excel en red", guardar_excel_red)]
    if config.DB_ENABLED:
        destinos.append(("SQL Server", guardarBBDD))

    guardados, avisos = [], []
    for nombre, funcion in destinos:
        try:
            funcion(data)
            guardados.append(nombre)
        except Exception as e:
            logger.exception("Error guardando en %s", nombre)
            avisos.append(f"No se pudo guardar en {nombre}: {e}")

    if not guardados:
        return jsonify({"error": "No se pudo guardar en ningún destino", "warnings": avisos}), 500
    return jsonify({"message": "Datos guardados correctamente", "saved": guardados, "warnings": avisos})


if __name__ == "__main__":
    app.run(host=config.APP_HOST, port=config.APP_PORT, debug=config.FLASK_DEBUG)
