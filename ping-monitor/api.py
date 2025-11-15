# api.py - programer-75/ping-monitor v2.0
from flask import Flask, jsonify
from db import DB

app = Flask(__name__)
db = DB()

@app.route("/api/v1/servers")
def api_servers():
    data = db.get_all_status()
    return jsonify([{
        "name": r[0], "host": r[1], "type": r[2],
        "status": bool(r[3]), "last_check": r[4]
    } for r in data])

@app.route("/api/v1/health")
def health():
    return jsonify({"status": "ok", "service": "ping-monitor", "author": "programer-75"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)