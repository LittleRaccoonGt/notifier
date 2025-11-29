from app.bot import bot
from app.config import settings
from app.schemas import Notification


LEVEL = {
    "DEBUG": "☑️ <code>DEBUG</code> ☑️",
    "INFO": "ℹ️️ <code>INFO </code>ℹ️️",
    "WARN": "⚠️ <code>WARN </code>⚠️",
    "ERROR": "⭕ <code>ERROR</code> ⭕",
    "FATAL": "❌ <code>FATAL</code> ❌",
}


async def send_notification(data: Notification):
    """Sends notification if `data.message` in `LEVEL`"""
    level = LEVEL.get(data.level.upper())

    if not level:
        return False
    
    text = (
        f"{level}\n"
        f"<b>Service</b>: <u>{data.service}</u>\n"
        f"<b>Message</b>: {data.message}\n"
        f"<b>Timestamp</b>: {data.timestamp.strftime(r"%Y.%m.%d %H:%M:%S")}\n"
    )

    await bot.send_message(chat_id=settings.chat_id, text=text)
    return True 
