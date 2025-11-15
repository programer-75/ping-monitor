# bot.py
from telegram.ext import Application, CommandHandler, MessageHandler, filters
from db import DB

db = DB()

async def start(update, context):
    await update.message.reply_text("ping-monitor v2.0 by programer-75\n/start | /status | /up | /down")

async def status(update, context):
    data = db.get_all_status()
    msg = "وضعیت سرورها:\n"
    for s in data:
        status = "UP" if s[3] else "DOWN"
        msg += f"{status} {s[0]} ({s[1]})\n"
    await update.message.reply_text(msg)

async def add_server(update, context):
    try:
        name, host = update.message.text.split()[1:]
        db.add_server(name, host, "ping")
        await update.message.reply_text(f"اضافه شد: {name}")
    except:
        await update.message.reply_text("فرمت: /add name host.com")

app = Application.builder().token(config['telegram']['bot_token']).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("status", status))
app.add_handler(CommandHandler("up", lambda u,c: status(u,c)))  # alias
app.run_polling()