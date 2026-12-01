"""@file main.py
@brief Aplicación Flask con métricas para Prometheus y logs en JSON.
"""
import json
import logging
import os

from flask import Flask, Response
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST

from utils import saludo

app = Flask(__name__)

## Contador de peticiones HTTP (Prometheus lo expone como http_requests_total)
REQUESTS = Counter("http_requests", "Total de peticiones HTTP", ["endpoint"])

os.makedirs("logs", exist_ok=True)


class JsonFormatter(logging.Formatter):
    """@brief Da formato JSON a cada línea de log."""
    def format(self, record):
        return json.dumps({"level": record.levelname, "message": record.getMessage()})


handler = logging.FileHandler("logs/app.log")
handler.setFormatter(JsonFormatter())
log = logging.getLogger("appsegura")
log.setLevel(logging.INFO)
log.addHandler(handler)


@app.route("/")
def index():
    """@brief Endpoint principal.
    @return Un saludo en texto.
    """
    REQUESTS.labels(endpoint="/").inc()
    log.info("Visita a /")
    return saludo("DevSecOps")


@app.route("/error")
def error():
    """@brief Endpoint que genera un log de nivel ERROR (para Kibana)."""
    REQUESTS.labels(endpoint="/error").inc()
    log.error("Error simulado en /error")
    return "Error simulado", 500


@app.route("/metrics")
def metrics():
    """@brief Expone las métricas para Prometheus."""
    return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)