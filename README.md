# Telegram Notifier

Простой HTTP-сервис для отправки уведомлений в Telegram-группу через [aiogram](https://github.com/aiogram/aiogram).

## Эндпоинт

`POST /notify`

### Параметры запроса (JSON):

- `service`: имя сервиса
- `level`: уровень уведомления (`Info`, `Warning`, и т.д.)
- `message`: текст уведомления
- `timestamp`: время события

## Пример запроса

```json
{
    "service": "auth",
    "level": "Warning",
    "message": "Failed login attempt",
    "timestamp": "2024-06-10T12:34:56Z"
}
```

## Оповещение

Уведомление отправляется в Telegram-группу с помощью aiogram.
