# web.py - programer-75/ping-monitor v2.0
from flask import Flask, render_template, jsonify
import sqlite3
from datetime import datetime
import json

app = Flask(__name__)

def get_db():
    conn = sqlite3.connect('logs/monitor.db')
    conn.row_factory = sqlite3.Row
    return conn

@app.route("/")
def dashboard():
    conn = get_db()
    servers = conn.execute("""
        SELECT name, host, type, status, last_check 
        FROM servers 
        ORDER BY name
    """).fetchall()
    conn.close()
    return render_template("dashboard.html", servers=servers)

@app.route("/api/status")
def api_status():
    conn = get_db()
    servers = conn.execute("""
        SELECT name, host, type, status, last_check 
        FROM servers
    """).fetchall()
    
    history = conn.execute("""
        SELECT name, status, timestamp 
        FROM history 
        ORDER BY timestamp DESC 
        LIMIT 100
    """).fetchall()
    
    conn.close()
    
    return jsonify({
        "servers": [dict(s) for s in servers],
        "history": [dict(h) for h in history],
        "updated": datetime.now().isoformat()
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)