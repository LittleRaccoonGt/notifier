from datetime import datetime

from pydantic import BaseModel


class Notification(BaseModel):
    service: str
    level: str
    message: str
    timestamp: datetime


class SuccessResponse(BaseModel):
    success: bool = True


class DeniedResponse(BaseModel):
    success: bool = False
    details: str = "Неверный `Level`. Используйте `Debug`, `Info`, `Warn`, `Error` или `Fatal`"
