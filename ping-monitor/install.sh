#!/bin/bash
# install.sh - programer-75/ping-monitor v2.0
echo "نصب ping-monitor v2.0 by programer-75..."

git clone https://github.com/programer-75/ping-monitor
cd ping-monitor
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt --quiet

# systemd service
sudo cp service/ping-monitor.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable ping-monitor.service

echo "نصب کامل شد!"
echo "config.yaml رو ویرایش کن و اجرا کن:"
echo "sudo systemctl start ping-monitor.service"