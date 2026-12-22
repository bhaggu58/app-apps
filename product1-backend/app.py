import os
import socket
from datetime import datetime, timezone

from flask import Flask, jsonify

app = Flask(__name__)

APP_VERSION = os.getenv("APP_VERSION", "1.0.0")
APP_ENV = os.getenv("APP_ENV", "production")
PORT = int(os.getenv("PORT", 5000))


@app.get("/api/message")
def message():
    return jsonify({
        "message": "Hello from the App1 backend 👋",
        "served_by": socket.gethostname(),
        "version": APP_VERSION,
        "environment": APP_ENV,
        "timestamp": datetime.now(timezone.utc).isoformat(),
    })


@app.get("/health")
def health():
    return jsonify({"status": "UP", "service": "product1-backend"}), 200


@app.get("/ready")
def ready():
    return jsonify({"status": "READY"}), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=PORT)
