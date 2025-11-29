from fastapi import FastAPI

import asyncio

from app.config import settings
from app.bot import bot, dispatcher
from app.notifier import send_notification
from app.schemas import Notification, SuccessResponse, DeniedResponse


def start_bot():
    asyncio.create_task(dispatcher.start_polling(bot))


app = FastAPI(
    title="Telegram Service Notifier 📣",
    description=("""
        # Telegram Notifier
        Простой HTTP-сервис для отправки уведомлений в Telegram-группу через [aiogram](https://github.com/aiogram/aiogram).
        ## Оповещение
        Уведомление отправляется в Telegram-группу c помощью aiogram."""
    )
)


@app.post(
    path="/notify",
    summary="Послать оповещение",
    responses={
        200: SuccessResponse.model_json_schema(), 
        400: DeniedResponse.model_json_schema(),
    },
)
async def notify(data: Notification):
    success = await send_notification(data)
    return SuccessResponse() if success else DeniedResponse()


@app.on_event("startup")
async def startup_event():
    start_bot()
