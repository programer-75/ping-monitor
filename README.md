<div align="center">

# ping-monitor v2.1  
**مانیتورینگ هوشمند سرورها — ۲۴/۷، تلگرام، داشبورد زنده**

![GitHub stars](https://img.shields.io/github/stars/programer-75/ping-monitor?style=social)
![GitHub forks](https://img.shields.io/github/forks/programer-75/ping-monitor?style=social)
![GitHub license](https://img.shields.io/github/license/programer-75/ping-monitor)
![Version](https://img.shields.io/badge/version-v2.1-blue)

> **ساخته شده در ایران** توسط **مهدیار (programer-75)**  
> **CTF | Pentest | DevSecOps | Linux Admin**

![demo](https://raw.githubusercontent.com/programer-75/ping-monitor/main/demo.gif)

</div>

---

## ویژگی‌های خفن

| ویژگی | توضیح |
|-------|-------|
| **چند نوع چک** | پینگ + HTTP + TCP |
| **تلگرام بات** | `/status`, `/up`, `/down` |
| **داشبورد زنده** | Chart.js + RTL + Dark Mode |
| **API REST** | `GET /api/v1/servers` |
| **لاگ‌گیری** | SQLite + CSV |
| **نصب با ۱ خط** | `curl ... | bash` |
| **اجرای خودکار** | `systemd` + Docker |

---

## نصب سریع (لینوکس / VPS)

```bash
curl -sSL https://raw.githubusercontent.com/programer-75/ping-monitor/main/install.sh | bash
