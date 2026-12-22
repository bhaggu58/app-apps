import json
import os
import socket
import urllib.request

from flask import Flask, jsonify

app = Flask(__name__)

APP_VERSION = os.getenv("APP_VERSION", "1.0.0")
PORT = int(os.getenv("PORT", 5000))
# Backend lives in another namespace, so use its cluster DNS name.
BACKEND_URL = os.getenv(
    "BACKEND_URL",
    "http://product1-backend-svc.product1-backend.svc.cluster.local",
)

PAGE = """<!DOCTYPE html>
<html><head><title>App1 Frontend</title>
<style>body{{font-family:sans-serif;max-width:640px;margin:40px auto}}
.card{{border:1px solid #ccc;border-radius:8px;padding:16px;margin:12px 0}}
.err{{color:#b00020}}</style></head>
<body>
<h1>App1 Frontend</h1>
<div class="card"><b>Frontend pod:</b> {frontend_host}<br><b>Version:</b> {version}</div>
<div class="card"><h3>Response from backend</h3>{backend}</div>
</body></html>"""


def call_backend():
    with urllib.request.urlopen(f"{BACKEND_URL}/api/message", timeout=3) as r:
        return json.loads(r.read())


@app.get("/")
def home():
    try:
        data = call_backend()
        backend = (f"<b>Message:</b> {data['message']}<br>"
                   f"<b>Backend pod:</b> {data['served_by']}<br>"
                   f"<b>Backend version:</b> {data['version']}")
    except Exception as e:  # show the failure instead of a 500
        backend = f"<span class='err'>Backend unreachable at {BACKEND_URL}: {e}</span>"
    return PAGE.format(frontend_host=socket.gethostname(),
                       version=APP_VERSION, backend=backend)


@app.get("/health")
def health():
    return jsonify({"status": "UP", "service": "product1-frontend"}), 200


@app.get("/ready")
def ready():
    return jsonify({"status": "READY"}), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=PORT)
