# db.py - programer-75/ping-monitor v2.0
import sqlite3, yaml, telegram, os
from datetime import datetime

with open("config.yaml", "r", encoding="utf-8") as f:
    config = yaml.safe_load(f)

bot = telegram.Bot(token=config['telegram']['bot_token'])
chat_id = config['telegram']['chat_id']

class DB:
    def __init__(self):
        os.makedirs("logs", exist_ok=True)
        self.conn = sqlite3.connect('logs/monitor.db')
        self.conn.execute("""
            CREATE TABLE IF NOT EXISTS servers (
                name TEXT PRIMARY KEY,
                host TEXT,
                type TEXT,
                status INTEGER,
                last_check TEXT
            )
        """)
        self.conn.execute("""
            CREATE TABLE IF NOT EXISTS history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT,
                status INTEGER,
                timestamp TEXT
            )
        """)
        self.conn.commit()

    def log_status(self, name, host, status, type_):
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.conn.execute("""
            INSERT OR REPLACE INTO servers (name, host, type, status, last_check)
            VALUES (?, ?, ?, ?, ?)
        """, (name, host, type_, int(status), now))
        self.conn.execute("""
            INSERT INTO history (name, status, timestamp) VALUES (?, ?, ?)
        """, (name, int(status), now))
        self.conn.commit()

    def get_status(self, name):
        cur = self.conn.execute("SELECT status FROM servers WHERE name = ?", (name,))
        row = cur.fetchone()
        return bool(row[0]) if row else None

    def get_all_status(self):
        return self.conn.execute("SELECT name, host, type, status, last_check FROM servers").fetchall()

    def send_alert(self, name, host, status):
        msg = f"{'UP' if status else 'DOWN'} {name} ({host}) — {datetime.now().strftime('%H:%M')}"
        try:
            bot.send_message(chat_id=chat_id, text=msg)
        except: pass