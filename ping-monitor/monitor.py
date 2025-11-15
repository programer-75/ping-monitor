# monitor.py - programer-75/ping-monitor v2.0
import yaml, time, threading, socket, subprocess, requests
from datetime import datetime
from db import DB

with open("config.yaml", "r", encoding="utf-8") as f:
    config = yaml.safe_load(f)

db = DB()
lock = threading.Lock()

def check_ping(host):
    return subprocess.run(["ping", "-c", "1", "-W", str(config['monitor']['timeout']), host],
                         stdout=subprocess.DEVNULL).returncode == 0

def check_http(host, path):
    try:
        r = requests.get(f"https://{host}{path}", timeout=config['monitor']['timeout'], verify=False)
        return r.status_code < 400
    except:
        return False

def check_tcp(host, port):
    try:
        s = socket.socket()
        s.settimeout(config['monitor']['timeout'])
        s.connect((host, port))
        s.close()
        return True
    except:
        return False

def monitor_server(server):
    name = server['name']
    host = server['host']
    type_ = server['type']
    port = server['port']
    path = server.get('path', '/')

    for _ in range(config['monitor']['retry'] + 1):
        if type_ == "ping": status = check_ping(host)
        elif type_ == "http": status = check_http(host, path)
        elif type_ == "tcp": status = check_tcp(host, port)
        if status: break
        time.sleep(1)
    else:
        status = False

    with lock:
        prev = db.get_status(name)
        if prev is None or prev != status:
            db.log_status(name, host, status, type_)
            db.send_alert(name, host, status)  # تلگرام

    time.sleep(0.1)

def start_monitoring():
    print(f"[{datetime.now().strftime('%H:%M')}] ping-monitor v2.0 شروع شد | {len(config['servers'])} سرور")
    while True:
        threads = []
        for server in config['servers']:
            t = threading.Thread(target=monitor_server, args=(server,))
            t.start()
            threads.append(t)
        for t in threads: t.join()
        time.sleep(config['monitor']['interval'])