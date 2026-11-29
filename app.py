
import logging
import time
import os

from flask import Flask, jsonify, request, send_from_directory, g
from prometheus_client import Counter, Histogram
from prometheus_client import generate_latest, CONTENT_TYPE_LATEST

app = Flask(__name__)

# Configuracion de logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)

logger = logging.getLogger("cloudflow")

# Metricas de Prometheus
REQUEST_COUNT = Counter(
    "cloudflow_http_requests_total",
    "Total de solicitudes HTTP",
    ["method", "endpoint", "status"]
)

REQUEST_DURATION = Histogram(
    "cloudflow_http_request_duration_seconds",
    "Duracion de solicitudes HTTP",
    ["method", "endpoint"]
)


@app.before_request
def before_request():
    g.start_time = time.perf_counter()


@app.after_request
def after_request(response):

    duration = time.perf_counter() - g.start_time
    endpoint = request.url_rule.rule if request.url_rule else "unknown"

    if endpoint == "/metrics":
        return response

    REQUEST_COUNT.labels(
        request.method,
        endpoint,
        str(response.status_code)
    ).inc()

    REQUEST_DURATION.labels(
        request.method,
        endpoint
    ).observe(duration)

    level = logging.ERROR if response.status_code >= 500 else logging.INFO

    logger.log(
        level,
        "method=%s endpoint=%s status=%s duration=%.4fs",
        request.method,
        endpoint,
        response.status_code,
        duration
    )

    return response


@app.route("/")
def home():
    return send_from_directory(app.root_path, "index.html")


@app.route("/health")
def health():
    return jsonify({"status": "healthy"}), 200


@app.route("/api/status")
def status():
    return jsonify({
        "service": "cloudflow-devops",
        "status": "running",
        "version": "3.0.0"
    }), 200


@app.route("/metrics")
def metrics():
    return generate_latest(), 200, {
        "Content-Type": CONTENT_TYPE_LATEST
    }


@app.route("/api/error")
def simulated_error():

    if os.getenv("ENABLE_TEST_ERRORS") != "1":
        return jsonify({"error": "Not found"}), 404

    return jsonify({
        "error": "Controlled test error"
    }), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
